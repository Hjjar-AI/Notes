---
title: Word - Remove All Images with VBA
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Word - Remove All Images with VBA

<details>
<summary>Guide sections</summary>

- [Choose the scope and OLE behavior](#guide-section-1)
- [Install, run, and reuse](#guide-section-2)
- [How the saved macro works](#guide-section-3)
- [Exceptions and troubleshooting](#guide-section-4)
- [Complete source examples](#guide-section-5)

</details>

A compact reference to the saved macro, its intended coverage, installation, alternatives, and known limitations. The original code is preserved below; its “foolproof/tested/production-ready” labels were not runtime verification in this workspace.

<a id="guide-section-1"></a>

## Choose the scope and OLE behavior

| Variant/object | Source behavior |
|---|---|
| Original `For Each objPic In ActiveDocument.Shapes` loop | Deletes all main-body shapes, including non-picture text boxes, arrows, flowcharts, SmartArt, equations, and OLE; misses InlineShapes and other stories. Forward deletion can shift collection indexes. Retained as the original unsuitable example. |
| Comprehensive macro | Intended to process main story and NextStoryRange chains: headers (first/even/odd), footers, footnotes, endnotes, comments, tables, and text boxes. Reverse-index loops delete matching InlineShape/Shape types. |
| Quick macro | Main body only; removes `wdInlineShapePicture` and `msoPicture`, without linked-picture/story traversal. |
| Inline picture types | `wdInlineShapePicture`, `wdInlineShapeLinkedPicture`, `wdInlineShapePictureBullet`; inline embedded OLE case is commented out. |
| Floating picture/OLE types | `msoPicture`, `msoLinkedPicture`, **msoEmbeddedOLEObject and msoLinkedOLEObject are included by default in the actual saved code**. This can remove floating Excel sheets/PDFs, despite the original guide elsewhere saying non-picture OLE is preserved. |
| Strict OLE filtering | Uncomment the ProgID check for `*Picture*`/`*Image*` (example `Paint.Picture`), or remove OLE deletion cases when vital embedded objects must remain. |

Intended picture coverage: JPG/PNG/GIF/BMP, linked images, picture bullets, images in table cells, headers/footers, text boxes, footnotes/endnotes, and comments. Intended retained content: text, table structure/cells/borders/formatting, SmartArt, charts, text boxes themselves, arrows/lines/rectangles/autoshapes, and WordArt unless represented as a picture. OLE exceptions follow the code caveat above.

<a id="guide-section-2"></a>

## Install, run, and reuse

1. Save a copy with **File → Save As**, e.g. `MyDocument_backup.docx`; use a small representative dummy document before important content. Source says Ctrl+Z cannot recover the macro's deletions; backup or closing without saving is its recovery advice.
2. Open **File → Options → Trust Center → Trust Center Settings → Macro Settings**. Saved options: “Disable all macros with notification” then **Enable Content**, or temporary “Enable all macros” (not for long-term use). The source also mentions **Trust access to the VBA project object model** for editing/saving. Restore settings afterwards; source example: “Disable all macros without notification”.
3. Press **Alt+F11**, then **Insert → Module**. Paste both `DeleteAllImages_Comprehensive` and `ProcessRangeForPictures`.
4. For reuse in the document, **Ctrl+S** and accept **.docm**. A one-time run need not save the macro. **Alt+Q** returns to Word.
5. **Alt+F8 → DeleteAllImages_Comprehensive → Run**, or place the VBA cursor in that subroutine and press **F5**. The macro displays a completion message; duration depends on document size.
6. For reuse across documents, expand **Normal/Normal.dotm** in VBA's Project panel, insert a module under **Modules**, paste, and save. It then appears in Alt+F8 for other documents.

<a id="guide-section-3"></a>

## How the saved macro works

ScreenUpdating=False avoids flicker and improves speed; DisplayAlerts=False suppresses confirmations. StoryRanges plus NextStoryRange visit story chains. Both picture collections use `Count To 1 Step -1` so deletion does not shift unvisited indexes. Select Case restricts object types; helper code deletes qualifying objects, restores updates/alerts, and reports completion. The exact ProgID option and both macros remain below.

<a id="guide-section-4"></a>

## Exceptions and troubleshooting

| Issue | Source explanation/response |
|---|---|
| Linked image | Deletes the document shape/field, not the external source file; handled by wdInlineShapeLinkedPicture/msoLinkedPicture. |
| Grouped shapes | Group is msoGroup; contained pictures are not traversed. Ungrouping or additional recursive handling would be needed and may disrupt other elements. |
| Drawing canvas | Non-picture container remains; recursive add-in traversal may be needed, especially in older documents. |
| Watermark/background/page border | Floating-picture watermark can be removed; text watermark (msoTextEffect/WordArt) remains. Page borders are formatting and remain. Investigate representation if images persist. |
| Protected range / error 4605 | **Review → Restrict Editing → Stop Protection** before use; protected form sections may fail. |
| Error 438 / malformed OLE ProgID | Remove/comment msoEmbeddedOLEObject/msoLinkedOLEObject cases. Source alternative: On Error Resume Next before the loop, explicitly marked not recommended. |
| Macro cannot be found | Check the VBA project tree, module placement, pasted routines, and module save. |
| Header/footer image remains | Check NextStoryRange traversal and drawing-canvas containment. |
| Large document / thousands of images | Disable screen updating (already in code), close other apps, work on a copy, or split/process/merge sections. Original also suggests Application.Calculation=xlCalculationManual “if Excel linked”; retained as an unverified source suggestion. |
| Excel object pasted into Word | Native picture is deleted; OLE depends on the enabled floating/inline cases. |
| Need deletion log | Current macro produces no item log; a text-file logging modification would be needed. |
| .doc versus .docx | Source says both use the same VBA object model. Use .docm when saving the macro in a modern document. |


<a id="guide-section-5"></a>

## Complete source examples

Examples and their code comments are preserved verbatim.

<details>
<summary>1. The Problem – Why Simple Macros Are Dangerous</summary>

```vb
For Each objPic In ActiveDocument.Shapes
    objPic.Delete
Next objPic
```

</details>

<details>
<summary>2. The Ultimate Comprehensive Macro</summary>

```vb
Sub DeleteAllImages_Comprehensive()
    
    ' ------------------------------------------------------------
    ' PURPOSE : Deletes every image (picture) from the entire Word document,
    '           including inline pictures, floating pictures, pictures inside
    '           tables, headers, footers, text boxes, footnotes, and comments.
    '           All non‑picture content remains untouched.
    '
    ' USAGE   : Press Alt+F8, select this macro, and click Run.
    '           A confirmation message appears when finished.
    ' ------------------------------------------------------------
    
    Dim rngStory As Range
    Dim rngSubStory As Range
    Dim lngIndex As Long
    Dim shp As Shape
    Dim inlshp As InlineShape
    
    ' ---- Step 1: Turn off screen updates and alerts for speed ----
    Application.ScreenUpdating = False
    Application.DisplayAlerts = False
    
    ' ---- Step 2: Loop through every "story" (main doc, headers, footers, etc.) ----
    For Each rngStory In ActiveDocument.StoryRanges
        
        ' Process the current story range
        Call ProcessRangeForPictures(rngStory)
        
        ' ---- Step 3: Handle linked sub‑stories (e.g., multiple headers/footers) ----
        Set rngSubStory = rngStory
        Do While Not (rngSubStory Is Nothing)
            Call ProcessRangeForPictures(rngSubStory)
            Set rngSubStory = rngSubStory.NextStoryRange
        Loop
        
    Next rngStory
    
    ' ---- Step 4: Restore settings ----
    Application.ScreenUpdating = True
    Application.DisplayAlerts = True
    
    ' ---- Step 5: Inform the user ----
    MsgBox "All images have been successfully deleted from the entire document." & vbCrLf & _
           "Headers, footers, tables, text boxes, and all other content remain unchanged.", _
           vbInformation, "Deletion Complete"
           
End Sub

' ------------------------------------------------------------
' Helper Subroutine – processes a single Range object
' ------------------------------------------------------------
Private Sub ProcessRangeForPictures(ByRef rng As Range)
    
    Dim lngIndex As Long
    Dim shp As Shape
    Dim inlshp As InlineShape
    
    ' ------ A) Delete INLINE pictures (in‑line with text, including inside tables) ------
    ' Loop backwards so deletion does not affect indexes of remaining items.
    For lngIndex = rng.InlineShapes.Count To 1 Step -1
        Set inlshp = rng.InlineShapes(lngIndex)
        
        ' Only delete genuine image types – keep charts, SmartArt, OLE objects, etc.
        Select Case inlshp.Type
            Case wdInlineShapePicture,          ' Standard picture
                 wdInlineShapeLinkedPicture,    ' Linked picture
                 wdInlineShapePictureBullet     ' Picture used as a bullet
                 ' (Optionally, uncomment the next line to also delete OLE picture objects)
                 ' wdInlineShapeEmbeddedOLEObject ' – use with caution (see notes below)
                
                inlshp.Delete
                
            Case Else
                ' Do nothing – preserve all other inline objects
        End Select
    Next lngIndex
    
    ' ------ B) Delete FLOATING pictures (free‑floating shapes) ------
    For lngIndex = rng.Shapes.Count To 1 Step -1
        Set shp = rng.Shapes(lngIndex)
        
        ' Only delete genuine picture shapes – keep text boxes, arrows, charts, etc.
        Select Case shp.Type
            Case msoPicture,              ' Standard picture
                 msoLinkedPicture,        ' Linked picture
                 msoEmbeddedOLEObject,    ' Embedded OLE object (e.g., Paint picture) – see notes
                 msoLinkedOLEObject       ' Linked OLE object – see notes
                
                ' --- Extra safety check for OLE objects: only delete if it is a picture ---
                ' (Optional – uncomment if you want to strictly verify)
                ' If shp.Type = msoEmbeddedOLEObject Or shp.Type = msoLinkedOLEObject Then
                '     If Not (shp.OLEFormat.ProgID Like "*Picture*" Or _
                '             shp.OLEFormat.ProgID Like "*Image*") Then
                '         Exit Select ' Skip deletion if it is not a picture OLE
                '     End If
                ' End If
                
                shp.Delete
                
            Case Else
                ' Do nothing – keep all other floating elements
        End Select
    Next lngIndex
    
End Sub
```

</details>

<details>
<summary>A) OLE Objects (Embedded/Linked)</summary>

```vb
If shp.Type = msoEmbeddedOLEObject Or shp.Type = msoLinkedOLEObject Then
    If Not (shp.OLEFormat.ProgID Like "*Picture*" Or _
            shp.OLEFormat.ProgID Like "*Image*") Then
        Exit Select ' Skip deletion – this is not a picture
    End If
End If
```

</details>

<details>
<summary>12. Alternative – A Quick One‑Liner for Immediate Use</summary>

```vb
Sub DeleteImagesQuick()
    Dim i As Long
    For i = ActiveDocument.InlineShapes.Count To 1 Step -1
        If ActiveDocument.InlineShapes(i).Type = wdInlineShapePicture Then ActiveDocument.InlineShapes(i).Delete
    Next i
    For i = ActiveDocument.Shapes.Count To 1 Step -1
        If ActiveDocument.Shapes(i).Type = msoPicture Then ActiveDocument.Shapes(i).Delete
    Next i
End Sub
```

</details>
