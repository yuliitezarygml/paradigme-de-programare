Attribute VB_Name = "Macrocomenzi"
' Lucrarea de laborator 2 - Paradigma scriptica (VBA in Excel)
' Sarcina 1
'
' Cum se foloseste:
'   1. Deschide Excel, Tools > Macro > Visual Basic Editor  (sau Alt+F11 / Option+F11)
'   2. File > Import File... si alege acest fisier (Macrocomenzi.bas)
'   3. Ruleaza mai intai macrocomanda "PregatesteDateDeTest"
'   4. Apoi ruleaza oricare macrocomanda: Tools > Macro > Macros... > alegi > Run
'
' Fiecare macrocomanda este o procedura separata:  Sub Nume() ... End Sub

Option Explicit   ' toate variabilele trebuie declarate cu Dim


' ============================================================
' 0. Pregatirea datelor de test (foile "Date", "Intrare", "Rezultate")
' ============================================================
Sub PregatesteDateDeTest()
    Dim foaie As Worksheet
    Dim i As Integer

    ' Foaia "Date": un tabel cu antet si numere in coloana B
    Set foaie = FoaieNouaSauExistenta("Date")
    foaie.Cells.Clear
    foaie.Range("A1").Value = "Produs"
    foaie.Range("B1").Value = "Cantitate"
    foaie.Range("C1").Value = "Pret"
    foaie.Range("A2:C2").Value = Array("Mere", 12, 15.5)
    foaie.Range("A3:C3").Value = Array("Pere", 7, 22)
    foaie.Range("A4:C4").Value = Array("Prune", 30, 18)
    foaie.Range("A5:C5").Value = Array("Struguri", 9, 35)
    foaie.Range("A6:C6").Value = Array("Caise", 21, 40)

    ' Foaia "Intrare": cateva valori in coloana A
    Set foaie = FoaieNouaSauExistenta("Intrare")
    foaie.Cells.Clear
    For i = 1 To 10
        foaie.Cells(i, 1).Value = "Element " & i
    Next i

    ' Foaia "Rezultate": goala, aici vom copia datele
    Set foaie = FoaieNouaSauExistenta("Rezultate")
    foaie.Cells.Clear

    Worksheets("Date").Activate
    MsgBox "Datele de test sunt gata: foile Date, Intrare si Rezultate.", vbInformation
End Sub


' Functie ajutatoare: exista deja o foaie cu acest nume?
Function FoaieExista(nume As String) As Boolean
    Dim foaie As Worksheet
    FoaieExista = False
    For Each foaie In ActiveWorkbook.Worksheets
        If LCase(foaie.Name) = LCase(nume) Then
            FoaieExista = True
            Exit Function
        End If
    Next foaie
End Function


' Functie ajutatoare: intoarce foaia cu acest nume (o creeaza daca nu exista)
Function FoaieNouaSauExistenta(nume As String) As Worksheet
    If Not FoaieExista(nume) Then
        Worksheets.Add(After:=Worksheets(Worksheets.Count)).Name = nume
    End If
    Set FoaieNouaSauExistenta = Worksheets(nume)
End Function


' ============================================================
' 1. Scrie textul "Salut !" in celula A1
' ============================================================
Sub ScrieSalut()
    Range("A1").Value = "Salut !"
End Sub


' ============================================================
' 2. Sterge continutul tuturor celulelor din foaia activa
' ============================================================
Sub StergeTotContinutul()
    Dim raspuns As VbMsgBoxResult
    raspuns = MsgBox("Sigur stergi tot continutul foii " & ActiveSheet.Name & "?", _
                     vbYesNo + vbQuestion)
    If raspuns = vbYes Then
        ActiveSheet.Cells.ClearContents
    End If
End Sub


' ============================================================
' 3. Completeaza coloana A cu numerele de la 1 la 50
' ============================================================
Sub CompleteazaColoanaA()
    Dim i As Integer
    For i = 1 To 50
        Cells(i, 1).Value = i        ' Cells(rand, coloana): coloana 1 = A
    Next i
End Sub


' ============================================================
' 4. Suma valorilor din coloana B, afisata in MsgBox
' ============================================================
Sub SumaColoaneiB()
    Dim ultimulRand As Long
    Dim i As Long
    Dim suma As Double

    ' gasim ultimul rand completat din coloana B
    ultimulRand = Cells(Rows.Count, "B").End(xlUp).Row

    suma = 0
    For i = 1 To ultimulRand
        If IsNumeric(Cells(i, "B").Value) And Not IsEmpty(Cells(i, "B").Value) Then
            suma = suma + Cells(i, "B").Value      ' textul (ex: antetul) este sarit
        End If
    Next i

    MsgBox "Suma valorilor din coloana B este: " & suma, vbInformation, "Suma"
End Sub


' ============================================================
' 5. Formateaza antetul tabelului: bold, fundal gri, text alb
' ============================================================
Sub FormateazaAntetul()
    Dim ultimaColoana As Long
    Dim antet As Range

    ' antetul = randul 1, de la coloana A pana la ultima coloana completata
    ultimaColoana = Cells(1, Columns.Count).End(xlToLeft).Column
    Set antet = Range(Cells(1, 1), Cells(1, ultimaColoana))

    antet.Font.Bold = True
    antet.Interior.Color = RGB(128, 128, 128)     ' gri
    antet.Font.Color = RGB(255, 255, 255)         ' alb
End Sub


' ============================================================
' 6. Gaseste celula cu valoarea maxima dintr-un interval si o coloreaza in galben
' ============================================================
' Intervalul: celulele selectate. Daca e selectata o singura celula,
' cautam in tot tabelul din foaie (UsedRange).
Sub EvidentiazaMaximul()
    Dim interval As Range
    Dim celula As Range
    Dim celulaMaxima As Range

    If Selection.Cells.Count > 1 Then
        Set interval = Selection
    Else
        Set interval = ActiveSheet.UsedRange
    End If

    For Each celula In interval.Cells
        If IsNumeric(celula.Value) And Not IsEmpty(celula.Value) Then
            If celulaMaxima Is Nothing Then
                Set celulaMaxima = celula
            ElseIf celula.Value > celulaMaxima.Value Then
                Set celulaMaxima = celula
            End If
        End If
    Next celula

    If celulaMaxima Is Nothing Then
        MsgBox "In interval nu exista numere.", vbExclamation
    Else
        celulaMaxima.Interior.Color = vbYellow
        MsgBox "Valoarea maxima este " & celulaMaxima.Value & _
               " in celula " & celulaMaxima.Address(False, False), vbInformation
    End If
End Sub


' ============================================================
' 7. Cere un nume si creeaza o foaie noua cu acest nume
' ============================================================
Sub CreeazaFoaieNoua()
    Dim nume As String
    nume = Trim(InputBox("Numele foii noi:", "Foaie noua"))

    If nume = "" Then
        Exit Sub                                  ' utilizatorul a apasat Cancel
    End If
    If FoaieExista(nume) Then
        MsgBox "Foaia """ & nume & """ exista deja.", vbExclamation
        Exit Sub
    End If

    Worksheets.Add(After:=Worksheets(Worksheets.Count)).Name = nume
    MsgBox "Foaia """ & nume & """ a fost creata.", vbInformation
End Sub


' ============================================================
' 8. Cere o valoare, o cauta in foaie si afiseaza adresa primei potriviri
' ============================================================
Sub CautaValoare()
    Dim valoare As String
    Dim gasit As Range

    valoare = InputBox("Ce valoare cauti?", "Cautare")
    If valoare = "" Then Exit Sub

    ' LookAt:=xlWhole = celula trebuie sa contina exact valoarea (nu doar o parte)
    Set gasit = ActiveSheet.Cells.Find(What:=valoare, LookIn:=xlValues, LookAt:=xlWhole)

    If gasit Is Nothing Then
        MsgBox "Valoarea """ & valoare & """ nu a fost gasita.", vbExclamation
    Else
        gasit.Select
        MsgBox "Prima potrivire este in celula " & gasit.Address(False, False), vbInformation
    End If
End Sub


' ============================================================
' 9. Afiseaza numele tuturor foilor in fereastra Immediate
' ============================================================
' Fereastra Immediate: in editorul VBA, View > Immediate Window (Ctrl+G).
Sub AfiseazaNumeleFoilor()
    Dim foaie As Worksheet
    Debug.Print "Foile din fisierul " & ActiveWorkbook.Name & ":"
    For Each foaie In ActiveWorkbook.Worksheets
        Debug.Print "  - " & foaie.Name
    Next foaie
End Sub


' ============================================================
' 10. Copiaza coloana A din foaia "Intrare" in coloana A din foaia "Rezultate"
' ============================================================
Sub CopiazaIntrareInRezultate()
    If Not FoaieExista("Intrare") Then
        MsgBox "Nu exista foaia ""Intrare"".", vbExclamation
        Exit Sub
    End If
    If Not FoaieExista("Rezultate") Then
        Worksheets.Add(After:=Worksheets(Worksheets.Count)).Name = "Rezultate"
    End If

    Worksheets("Intrare").Columns("A").Copy Destination:=Worksheets("Rezultate").Columns("A")
    MsgBox "Coloana A a fost copiata din ""Intrare"" in ""Rezultate"".", vbInformation
End Sub
