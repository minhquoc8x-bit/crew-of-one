# rut_form.ps1 — Rút FORM (chỉ cấu trúc) của file Excel .xlsx/.xlsm để gửi cho AI. KHÔNG in giá trị ô dữ liệu.
# Chạy được trên Windows PowerShell 5.1 có sẵn (không cài gì, không cần Excel, không cần Python).
#
# CÁCH 1 (chạy file):   powershell -ExecutionPolicy Bypass -File rut_form.ps1 "$env:USERPROFILE\Documents\bao-cao.xlsx" > form.txt
# CÁCH 2 (máy khoá chạy file .ps1): mở PowerShell, DÁN TOÀN BỘ nội dung file này vào, Enter, rồi gõ:
#        Get-FormExcel "$env:USERPROFILE\Documents\bao-cao.xlsx" | Out-File "$env:USERPROFILE\Desktop\form.txt" -Encoding utf8
# Thêm -CheTenSheet nếu tên sheet là tên khách/tên người (máy đổi thành Sheet1, Sheet2…).
# File .xls đời cũ: mở bằng Excel → File > Save As → chọn "Excel Workbook (*.xlsx)" rồi chạy với file mới.
# File có mật khẩu mở: máy không đọc được — mở bằng Excel, Save As một bản không mật khẩu ở máy mình rồi chạy.
#
# In ra: tên sheet · vùng dùng · dòng chữ phía trên bảng dạng [dòng chữ, N ký tự] · dòng tiêu đề cột (chữ tiêu đề) ·
#        ô gộp vùng tiêu đề · kiểu từng cột (số/ngày/chữ/công thức — chỉ ĐẾM) · số dòng · có macro/công thức không.
# Dòng tiêu đề có < 3 ô chữ (thường là tiêu đề nhóm, hay chứa tên) cũng bị che.
# ĐỌC LẠI form.txt TRƯỚC KHI GỬI: tiêu đề cột hiếm khi chứa tên thật, nhưng nếu có thì sửa tay.

function Get-FormExcel {
    param([Parameter(Mandatory = $true)][string]$Path, [switch]$CheTenSheet, [int]$SoDongDo = 40)
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    if (-not (Test-Path -LiteralPath $Path)) { "KHÔNG THẤY FILE: $Path"; return }
    $duoi = [IO.Path]::GetExtension($Path).ToLower()
    if ($duoi -eq '.xls') { "File .xls đời cũ: mở bằng Excel > File > Save As > Excel Workbook (*.xlsx), rồi chạy lại với file .xlsx."; return }
    if ($duoi -eq '.csv') {
        $dong = Get-Content -LiteralPath $Path -TotalCount 1 -Encoding UTF8
        "# FILE CSV — dòng tiêu đề: $dong"
        "# (chỉ in dòng đầu; số dòng: $((Get-Content -LiteralPath $Path -Encoding UTF8 | Measure-Object -Line).Lines))"
        return
    }
    try { $zip = [IO.Compression.ZipFile]::OpenRead((Resolve-Path -LiteralPath $Path).Path) }
    catch { "KHÔNG MỞ ĐƯỢC (file có mật khẩu, đang mở trong Excel, hoặc không phải .xlsx): $($_.Exception.Message)"; return }
    try {
        $docXml = {
            param($ten)
            $e = $zip.GetEntry($ten)
            if (-not $e) { return $null }
            $r = New-Object IO.StreamReader($e.Open(), [Text.Encoding]::UTF8)
            $x = New-Object xml
            $x.LoadXml($r.ReadToEnd()); $r.Close()
            return $x
        }
        $ten = @($zip.Entries | ForEach-Object { $_.FullName })
        "# FILE: " + [IO.Path]::GetFileName($Path)
        "- có macro: " + $(if ($ten -match 'vbaProject\.bin$') { 'có' } else { 'không' }) +
        " · liên kết ngoài: " + @($ten -match '^xl/externalLinks/externalLink\d+\.xml$').Count +
        " · Power Query/kết nối: " + $(if ($ten -contains 'xl/connections.xml') { 'có' } else { 'không' })

        # chuỗi dùng chung (chỉ dùng để in TIÊU ĐỀ, không in ô dữ liệu)
        $chuoi = New-Object System.Collections.Generic.List[string]
        $ss = & $docXml 'xl/sharedStrings.xml'
        if ($ss) { foreach ($si in $ss.sst.si) { $chuoi.Add(($si.SelectNodes('.//*[local-name()="t"]') | ForEach-Object { $_.InnerText }) -join '') } }
        # kiểu ngày theo style
        $laNgay = @()
        $st = & $docXml 'xl/styles.xml'
        if ($st) {
            $tuDinh = @{}
            if ($st.styleSheet.numFmts) {
                foreach ($f in $st.styleSheet.numFmts.numFmt) {
                    $code = ($f.formatCode.ToLower() -replace '"[^"]*"', '' -replace '\[[^\]]*\]', '')
                    $tuDinh[[int]$f.numFmtId] = ($code -match '[dy]')
                }
            }
            foreach ($xf in $st.styleSheet.cellXfs.xf) {
                $id = [int]$xf.numFmtId
                $laNgay += (($id -ge 14 -and $id -le 22) -or ($id -ge 45 -and $id -le 47) -or ($tuDinh.ContainsKey($id) -and $tuDinh[$id]))
            }
        }
        $wb = & $docXml 'xl/workbook.xml'
        $rel = & $docXml 'xl/_rels/workbook.xml.rels'
        $dich = @{}
        foreach ($r in $rel.Relationships.Relationship) { $dich[$r.Id] = $r.Target }
        $sheets = @($wb.workbook.sheets.sheet)
        "- số sheet: " + $sheets.Count
        $stt = 0
        foreach ($s in $sheets) {
            $stt++
            $rid = $s.GetAttribute('id', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships')
            $dich1 = $dich[$rid] -replace '^/', ''
            if ($dich1 -notmatch '^xl/') { $dich1 = 'xl/' + $dich1 }
            $tenSheet = if ($CheTenSheet) { "Sheet$stt" } else { $s.name }
            $an = if ($s.GetAttribute('state') -in @('hidden', 'veryHidden')) { " (ẩn)" } else { "" }
            ""
            "## SHEET: $tenSheet$an"
            $x = & $docXml $dich1
            if (-not $x) { "- (không đọc được — có thể là sheet biểu đồ)"; continue }
            $dau = @{}; $dem = @{}; $dongMax = 0; $cotMax = 0; $soCT = 0
            foreach ($row in $x.worksheet.sheetData.row) {
                foreach ($c in $row.c) {
                    if (-not $c.r) { continue }
                    $m = [regex]::Match($c.r, '^([A-Z]+)(\d+)$')
                    $cot = 0; foreach ($ch in $m.Groups[1].Value.ToCharArray()) { $cot = $cot * 26 + [int]$ch - 64 }
                    $dong = [int]$m.Groups[2].Value
                    $coF = [bool]$c.f; $coV = [bool]($c.v -or $c.is)
                    if (-not $coF -and -not $coV) { continue }
                    if ($coF) { $soCT++; $kieu = 'công thức' }
                    elseif ($c.t -in @('s', 'inlineStr', 'str')) { $kieu = 'chữ' }
                    elseif ($c.t -eq 'b') { $kieu = 'đúng/sai' }
                    elseif ($c.t -eq 'e') { $kieu = 'lỗi' }
                    else { $si = [int]$c.s; $kieu = if ($si -lt $laNgay.Count -and $laNgay[$si]) { 'ngày' } else { 'số' } }
                    if ($dong -le $SoDongDo) {
                        $chu = $null
                        if ($kieu -eq 'chữ') {
                            if ($c.t -eq 's') { $chu = $chuoi[[int]$c.v] }
                            elseif ($c.is) { $chu = $c.is.InnerText } else { $chu = [string]$c.v }
                        }
                        if (-not $dau.ContainsKey($dong)) { $dau[$dong] = @{} }
                        $dau[$dong][$cot] = @($kieu, $chu)
                    }
                    if (-not $dem.ContainsKey($cot)) { $dem[$cot] = @{} }
                    $dem[$cot][$dong] = $kieu
                    if ($dong -gt $dongMax) { $dongMax = $dong }
                    if ($cot -gt $cotMax) { $cotMax = $cot }
                }
            }
            $gop = @(); if ($x.worksheet.mergeCells) { $gop = @($x.worksheet.mergeCells.mergeCell | ForEach-Object { $_.ref }) }
            $tenCot = { param($n) $s2 = ''; while ($n -gt 0) { $n--; $s2 = [char](65 + $n % 26) + $s2; $n = [math]::Floor($n / 26) }; $s2 }
            $dongGop = { param($g, $i) [int]([regex]::Match(($g -split ':')[$i], '\d+').Value) }
            # dò dòng tiêu đề: nhiều ô chữ nhất, có số/ngày/công thức ở 3 dòng dưới
            $best = 0; $diemBest = 0
            foreach ($d in ($dau.Keys | Sort-Object)) {
                $soChu = @($dau[$d].Values | Where-Object { $_[0] -eq 'chữ' }).Count
                if ($soChu -lt 2) { continue }
                $coSo = $false
                foreach ($k in 1..3) { if ($dau.ContainsKey($d + $k)) { foreach ($v in $dau[$d + $k].Values) { if ($v[0] -in @('số', 'ngày', 'công thức')) { $coSo = $true } } } }
                $diem = $soChu + $(if ($coSo) { 3 } else { 0 })
                if ($diem -gt $diemBest) { $best = $d; $diemBest = $diem }
            }
            "- vùng dùng tới: cột $(& $tenCot $cotMax) · dòng $dongMax · ô công thức: $soCT · ô gộp: $($gop.Count)"
            if ($best -eq 0) { "- KHÔNG dò được dòng tiêu đề (gõ tay tiêu đề cột gửi cho AI)"; continue }
            $tang = @($best)
            $tren = $dau[$best - 1]
            if ($best -gt 1 -and $tren -and @($tren.Values | Where-Object { $_[0] -eq 'chữ' }).Count -ge 2 -and
                @($gop | Where-Object { (& $dongGop $_ 0) -le ($best - 1) -and (& $dongGop $_ 1) -ge ($best - 1) }).Count) { $tang = @($best - 1) + $tang }
            $duoi = $dau[$best + 1]
            if ($duoi -and @($duoi.Values | Where-Object { $_[0] -ne 'chữ' }).Count -eq 0 -and
                @($gop | Where-Object { (& $dongGop $_ 0) -eq $best -and (& $dongGop $_ 1) -gt $best }).Count) { $tang += ($best + 1) }
            foreach ($d in 1..($tang[0] - 1)) {
                if (-not $dau.ContainsKey($d)) { continue }
                $mt = foreach ($k in ($dau[$d].Keys | Sort-Object)) {
                    $v = $dau[$d][$k]
                    if ($v[0] -eq 'chữ') { "$(& $tenCot $k):[dòng chữ, $($v[1].Length) ký tự]" } else { "$(& $tenCot $k):<$($v[0])>" }
                }
                "- dòng $d (trên bảng): " + ($mt -join ' · ')
            }
            "- dòng tiêu đề: $($tang -join ', ') ($($tang.Count) tầng) · số dòng dưới tiêu đề: $($dongMax - $tang[-1])"
            foreach ($d in $tang) {
                $itChu = @($dau[$d].Values | Where-Object { $_[0] -eq 'chữ' }).Count -lt 3
                $mt = foreach ($k in ($dau[$d].Keys | Sort-Object)) {
                    $v = $dau[$d][$k]
                    if ($v[0] -ne 'chữ') { "$(& $tenCot $k)=<$($v[0])>" }
                    elseif ($itChu) { "$(& $tenCot $k)=[dòng chữ, $($v[1].Length) ký tự]" }
                    else { "$(& $tenCot $k)='$(($v[1] -replace '\s+', ' ').Trim())'" }
                }
                "  tầng dòng ${d}: " + ($mt -join ' | ')
            }
            $gopTD = @($gop | Where-Object { (& $dongGop $_ 0) -ge $tang[0] -and (& $dongGop $_ 0) -le $tang[-1] })
            if ($gopTD.Count) { "  ô gộp vùng tiêu đề: " + ($gopTD -join ', ') }
            "  kiểu cột (đếm ô dưới tiêu đề):"
            foreach ($k in ($dem.Keys | Sort-Object)) {
                $d2 = @{}
                foreach ($dd in $dem[$k].Keys) { if ($dd -gt $tang[-1]) { $kk = $dem[$k][$dd]; $d2[$kk] = 1 + [int]$d2[$kk] } }
                if ($d2.Count) { "    $(& $tenCot $k): " + (($d2.GetEnumerator() | Sort-Object Value -Descending | ForEach-Object { "$($_.Key) $($_.Value)" }) -join ', ') }
            }
        }
        ""
        "# Gửi AI: nội dung trên + (tuỳ) 2–3 dòng dữ liệu BỊA theo đúng kiểu từng cột. Không gửi file thật."
    }
    finally { $zip.Dispose() }
}

if ($args.Count -gt 0) {
    $p = $args[0]; $che = $args -contains '-CheTenSheet'
    if ($che) { Get-FormExcel -Path $p -CheTenSheet } else { Get-FormExcel -Path $p }
}
