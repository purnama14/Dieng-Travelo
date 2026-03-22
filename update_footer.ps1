$oldHtml1 = '<li><a href="katalog.html">Open Trip Dieng</a></li>
                        <li><a href="katalog.html">Private Tour Dieng</a></li>
                        <li><a href="katalog.html">Eksplor Selatan Jawa</a></li>
                        <li><a href="katalog.html">Custom Itinerary</a></li>'

$newHtml1 = '<li><a href="open-trip.html">Open Trip Dieng</a></li>
                        <li><a href="private-tour.html">Private Tour Dieng</a></li>
                        <li><a href="selatan-jawa.html">Eksplor Selatan Jawa</a></li>
                        <li><a href="custom-itinerary.html">Custom Itinerary</a></li>'

Get-ChildItem -Path "e:\html5\website dieng travelo" -Filter "*.html" | ForEach-Object {
    $content = Get-Content $_.FullName -Raw
    $content = $content.Replace($oldHtml1, $newHtml1)
    Set-Content -Path $_.FullName -Value $content -Encoding UTF8
}
