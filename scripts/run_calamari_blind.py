"""CPU-only blind inference. Selection contains image IDs/hashes, never gold text."""
import argparse
import hashlib
import json
import os
import time
from pathlib import Path

os.environ['CUDA_VISIBLE_DEVICES'] = ''
os.environ.setdefault('TF_CPP_MIN_LOG_LEVEL', '2')


def main():
    started=time.monotonic()
    p = argparse.ArgumentParser()
    p.add_argument('--selection', type=Path, required=True)
    p.add_argument('--checkpoint', nargs='+', required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--upgrade-copy',action='store_true',help='Allow checkpoint migration only in a separate working copy')
    args = p.parse_args()
    selection = json.loads(args.selection.read_text(encoding='utf-8'))
    for s in selection:
        if hashlib.sha256(Path(s['image']).read_bytes()).hexdigest() != s['image_sha256']:
            raise ValueError('image hash mismatch: ' + s['record_id'])
    from calamari_ocr.ocr.predict.predictor import MultiPredictor
    from calamari_ocr.ocr.dataset.datareader.file import FileDataParams
    from calamari_ocr.ocr.predict.params import PredictorParams
    import tensorflow as tf
    tf.config.threading.set_intra_op_parallelism_threads(4)
    tf.config.threading.set_inter_op_parallelism_threads(2)
    params=PredictorParams()
    params.device.gpus=[]
    params.pipeline.num_processes=1
    if args.upgrade_copy and any('runtime-copy' not in Path(c).parts for c in args.checkpoint):
        raise ValueError('Upgrade requires an explicitly named runtime-copy directory')
    predictor = MultiPredictor.from_paths(checkpoints=args.checkpoint, predictor_params=params, auto_update_checkpoints=args.upgrade_copy)
    data = FileDataParams()
    data.images = [s['image'] for s in selection]
    by_name = {Path(s['image']).stem: s['record_id'] for s in selection}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.output.exists():
        raise FileExistsError(args.output)
    with args.output.open('x', encoding='utf-8') as f:
        for i, sample in enumerate(predictor.predict(data)):
            _, prediction = sample.outputs
            rid = by_name[Path(sample.meta['id']).stem]
            f.write(json.dumps(dict(record_id=rid, ocr_raw=prediction.sentence, confidence=float(prediction.avg_char_probability)), ensure_ascii=False) + '\n')
            f.flush()
            if (i + 1) % 100 == 0:
                print('completed', i + 1, flush=True)
    import ctypes
    from ctypes import wintypes
    class Memory(ctypes.Structure):
        _fields_=[('cb',wintypes.DWORD),('faults',wintypes.DWORD)]+[(n,ctypes.c_size_t) for n in ['peak_working_set','working_set','peak_paged','paged','peak_nonpaged','nonpaged','pagefile','peak_pagefile']]
    memory=Memory();memory.cb=ctypes.sizeof(memory)
    ctypes.windll.kernel32.GetCurrentProcess.restype=wintypes.HANDLE
    ctypes.windll.psapi.GetProcessMemoryInfo.argtypes=[wintypes.HANDLE,ctypes.c_void_p,wintypes.DWORD]
    ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.windll.kernel32.GetCurrentProcess(),ctypes.byref(memory),memory.cb)
    stats=dict(samples=i+1,elapsed_seconds=time.monotonic()-started,peak_working_set_bytes=memory.peak_working_set,device='CPU',tensorflow=tf.__version__,checkpoints=args.checkpoint,worker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    args.output.with_suffix('.stats.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')


if __name__ == '__main__':
    main()
