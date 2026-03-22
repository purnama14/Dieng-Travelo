$files = Get-ChildItem -Path "e:\html5\website dieng travelo" -Filter "*.html"

$oldWrapper = '<div class="container" style="padding: 60px 24px; max-width: 900px; margin-top: -80px; position:relative; z-index:20;">'
$newWrapper = '<div class="container page-content-wrapper">'

$oldCard = '<div class="text-content" style="background: white; padding: 50px; border-radius: 24px; box-shadow: 0 20px 40px rgba(0,0,0,0.08); line-height: 1.8; color: var(--clr-gray-700);">'
$newCard = '<div class="text-content info-card">'

$oldBtn1 = 'class="btn-primary" style="padding: 16px 32px; font-size: 1.1rem;"'
$newBtn1 = 'class="btn-primary"'

$oldBtn2 = 'class="btn-primary" style="padding: 16px 32px; font-size: 1.1rem; background-color: #25D366;"'
$newBtn2 = 'class="btn-primary" style="background-color: #25D366;"'

foreach ($file in $files) {
    $content = Get-Content $file.FullName -Raw
    $modified = $false
    
    if ($content.Contains($oldWrapper)) {
        $content = $content.Replace($oldWrapper, $newWrapper)
        $modified = $true
    }
    if ($content.Contains($oldCard)) {
        $content = $content.Replace($oldCard, $newCard)
        $modified = $true
    }
    if ($content.Contains($oldBtn1)) {
        $content = $content.Replace($oldBtn1, $newBtn1)
        $modified = $true
    }
    if ($content.Contains($oldBtn2)) {
        $content = $content.Replace($oldBtn2, $newBtn2)
        $modified = $true
    }
    
    if ($modified) {
        Set-Content -Path $file.FullName -Value $content -Encoding UTF8
    }
}
