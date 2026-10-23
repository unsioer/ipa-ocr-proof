param([string]$InputFolder = 'derived\pilot\pages', [string]$OutputFile = 'data\pilot\windows_ocr.jsonl')
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType=WindowsRuntime]
$null = [Windows.Storage.FileAccessMode, Windows.Storage, ContentType=WindowsRuntime]
$null = [Windows.Storage.Streams.IRandomAccessStream, Windows.Storage.Streams, ContentType=WindowsRuntime]
$null = [Windows.Storage.Streams.InMemoryRandomAccessStream, Windows.Storage.Streams, ContentType=WindowsRuntime]
$null = [Windows.Storage.Streams.DataWriter, Windows.Storage.Streams, ContentType=WindowsRuntime]
$null = [Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics.Imaging, ContentType=WindowsRuntime]
$null = [Windows.Graphics.Imaging.SoftwareBitmap, Windows.Graphics.Imaging, ContentType=WindowsRuntime]
$null = [Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType=WindowsRuntime]
$null = [Windows.Globalization.Language, Windows.Globalization, ContentType=WindowsRuntime]
$taskAsTask = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.IsGenericMethod -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' } | Select-Object -First 1
function Await-Result($operation, [Type]$resultType) {
    $task = $taskAsTask.MakeGenericMethod($resultType).Invoke($null, @($operation))
    try { $task.Wait() } catch { throw $task.Exception.ToString() }
    return $task.Result
}
$taskEngine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new('en-US'))
$taskOutputPath = [IO.Path]::GetFullPath((Join-Path $PWD $OutputFile))
[IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($taskOutputPath)) | Out-Null
$taskWriter = [IO.StreamWriter]::new($taskOutputPath, $false, [Text.UTF8Encoding]::new($false))
try {
    foreach ($taskImage in Get-ChildItem -LiteralPath $InputFolder -Filter '*.png' | Sort-Object Name) {
        $taskStream = [Windows.Storage.Streams.InMemoryRandomAccessStream]::new()
        $taskDataWriter = [Windows.Storage.Streams.DataWriter]::new($taskStream)
        $taskDataWriter.WriteBytes([IO.File]::ReadAllBytes($taskImage.FullName))
        $null = Await-Result ($taskDataWriter.StoreAsync()) ([uint32])
        $taskDataWriter.DetachStream() | Out-Null
        $taskStream.Seek(0)
        $taskDecoder = Await-Result ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($taskStream)) ([Windows.Graphics.Imaging.BitmapDecoder])
        $taskBitmap = Await-Result ($taskDecoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
        $taskResult = Await-Result ($taskEngine.RecognizeAsync($taskBitmap)) ([Windows.Media.Ocr.OcrResult])
        $taskLines = @()
        foreach ($taskLine in $taskResult.Lines) {
            $taskWords = @()
            foreach ($taskWord in $taskLine.Words) {
                $taskRect = $taskWord.BoundingRect
                $taskWords += @{text=$taskWord.Text; bbox=@($taskRect.X,$taskRect.Y,$taskRect.Width,$taskRect.Height)}
            }
            $taskLines += @{text=$taskLine.Text; words=$taskWords}
        }
        $taskWriter.WriteLine((@{image=$taskImage.Name; engine='Windows.Media.Ocr/en-US'; text=$taskResult.Text; lines=$taskLines; text_angle=$taskResult.TextAngle} | ConvertTo-Json -Depth 10 -Compress))
        $taskBitmap.Dispose(); $taskStream.Dispose()
        Write-Output $taskImage.Name
    }
} finally { $taskWriter.Dispose() }
