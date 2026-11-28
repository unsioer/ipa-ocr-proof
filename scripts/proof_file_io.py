"""Publish generated proofreading files atomically on the local filesystem."""
import time


def replace_proof_file(staged, target, *, timeout=12):
    deadline = time.monotonic() + timeout
    while True:
        try:
            staged.replace(target)
            return
        except PermissionError as error:
            if getattr(error, 'winerror', None) not in (5, 32, 33):
                raise
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise PermissionError(f'无法替换 {target}。请检查文件占用或写入权限。') from error
            time.sleep(min(0.2, remaining))
