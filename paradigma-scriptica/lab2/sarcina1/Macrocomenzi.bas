Attribute VB_Name = "Macrocomenzi"
' Lucrarea de laborator 2 - Paradigma scriptica (VBA in Excel)
' Sarcina 1
'
' Cum se foloseste:
'   1. Deschide Excel, Tools > Macro > Visual Basic Editor  (sau Alt+F11 / Option+F11)
'   2. File > Import File... si alege acest fisier (Macrocomenzi.bas)
'   3. Ruleaza o macrocomanda: Tools > Macro > Macros... > alegi > Run
'
' Fiecare punct din sarcina este o procedura separata:  Sub Nume() ... End Sub
' Numele incepe cu numarul punctului: P01_..., P02_..., ..., P10_...
'
' Ce trebuie sa fie in foaie inainte de rulare:
'   punctele 4, 5, 8 - un mic tabel: antet in randul 1 (A1, B1, C1) si numere in coloana B
'   punctul 6        - selecteaza cu mouse-ul celulele cu numere (de ex. B2:B6)
'   punctul 10       - foile "Intrare" si "Rezultate" (le poti crea cu P07);
'                      in coloana A din "Intrare" scrie cateva valori (se poate cu P03)
'
' Ce apare din VBA in acest fisier:
'   Range("A1")                      celula A1
'   Cells(3, 1)                      celula din randul 3, coloana 1 (adica A3)
'   .Value                           continutul celulei
'   For i = 1 To 50 ... Next i       repeta pentru i = 1, 2, ..., 50
'   For Each x In ... Next x         repeta pentru fiecare element
'   If ... Then ... End If           "daca ... atunci ..."
'   MsgBox "text"                    fereastra cu un mesaj
'   InputBox("text")                 fereastra in care utilizatorul scrie ceva
'   "a" & "b"                        lipeste doua texte -> "ab"
'   RGB(rosu, verde, albastru)       o culoare


' ============================================================
' 1. Scrie textul "Salut !" in celula A1
' ============================================================
Sub P01_ScrieSalut()
    Range("A1").Value = "Salut !"
End Sub


' ============================================================
' 2. Sterge continutul tuturor celulelor din foaia activa
' ============================================================
' Mai intai intreaba, fiindca stergerea nu se poate anula.
Sub P02_StergeTot()
    If MsgBox("Sigur stergi tot continutul foii?", vbYesNo) = vbYes Then
        Cells.ClearContents              ' Cells = toate celulele din foaia activa
    End If
End Sub


' ============================================================
' 3. Completeaza coloana A cu numerele de la 1 la 50
' ============================================================
Sub P03_CompleteazaColoanaA()
    For i = 1 To 50
        Cells(i, 1).Value = i            ' Cells(rand, coloana): coloana 1 = A
    Next i
End Sub


' ============================================================
' 4. Suma valorilor din coloana B, afisata in MsgBox
' ============================================================
' Folosim functia SUM din Excel. Textul (de ex. antetul) nu se aduna.
Sub P04_SumaColoaneiB()
    suma = WorksheetFunction.Sum(Range("B:B"))
    MsgBox "Suma valorilor din coloana B este: " & suma
End Sub


' ============================================================
' 5. Formateaza antetul tabelului: font bold, fundal gri, text alb
' ============================================================
' Range("A1").CurrentRegion = tabelul care incepe in celula A1
' .Rows(1).Cells            = celulele din primul lui rand (antetul)
Sub P05_FormateazaAntetul()
    For Each celula In Range("A1").CurrentRegion.Rows(1).Cells
        celula.Font.Bold = True                       ' font ingrosat
        celula.Interior.Color = RGB(128, 128, 128)    ' fundal gri
        celula.Font.Color = RGB(255, 255, 255)        ' text alb
    Next celula
End Sub


' ============================================================
' 6. Gaseste celula cu valoarea maxima dintr-un interval si o coloreaza in galben
' ============================================================
' Intervalul = celulele selectate cu mouse-ul inainte de rulare (Selection).
' Folosim functia MAX din Excel, apoi cautam celula care are aceasta valoare.
Sub P06_EvidentiazaMaximul()
    maxim = WorksheetFunction.Max(Selection)
    For Each celula In Selection
        If celula.Value = maxim And celula.Value <> "" Then   ' <> "" = celula nu este goala
            celula.Interior.Color = RGB(255, 255, 0)          ' fundal galben
        End If
    Next celula
End Sub


' ============================================================
' 7. Cere un nume si creeaza o foaie noua cu acest nume
' ============================================================
Sub P07_CreeazaFoaie()
    nume = InputBox("Numele foii noi:")
    If nume <> "" Then                   ' gol = utilizatorul a apasat Cancel
        Worksheets.Add.Name = nume       ' adauga o foaie si ii pune numele
    End If
End Sub


' ============================================================
' 8. Cere o valoare, o cauta in foaie si afiseaza adresa primei potriviri
' ============================================================
' Trecem prin toate celulele folosite din foaie (UsedRange), rand cu rand.
Sub P08_CautaValoare()
    valoare = InputBox("Ce valoare cauti?")
    If valoare = "" Then
        Exit Sub                         ' utilizatorul a apasat Cancel
    End If

    For Each celula In ActiveSheet.UsedRange
        If celula.Text = valoare Then    ' .Text = textul afisat in celula
            MsgBox "Prima potrivire este in celula " & celula.Address
            Exit Sub                     ' am gasit, ne oprim
        End If
    Next celula

    MsgBox "Valoarea nu a fost gasita."
End Sub


' ============================================================
' 9. Afiseaza numele tuturor foilor in fereastra Immediate
' ============================================================
' Fereastra Immediate: in editorul VBA, View > Immediate Window (Ctrl+G).
Sub P09_NumeleFoilor()
    For Each foaie In Worksheets
        Debug.Print foaie.Name           ' Debug.Print = scrie in fereastra Immediate
    Next foaie
End Sub


' ============================================================
' 10. Copiaza coloana A din foaia "Intrare" in coloana A din foaia "Rezultate"
' ============================================================
' Foile "Intrare" si "Rezultate" trebuie sa existe deja (le poti crea cu P07).
Sub P10_CopiazaColoanaA()
    Worksheets("Intrare").Columns("A").Copy Worksheets("Rezultate").Columns("A")
End Sub
