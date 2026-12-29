---
title: "Πρότυπα για πτυχιακή εργασία, βιβλίο και σημειώσεις"
description: "Έξι έτοιμα πρότυπα με εικόνες: πτυχιακής και διπλωματικής, ακαδημαϊκό, λογοτεχνικό, κλασικό βιβλίο, ανάγνωσης στην οθόνη και εγχειριδίου."
---

# Πρότυπα

Αλλάζεις πρότυπο με μία γραμμή στο `book.yaml` (`template: classic`) χωρίς να
αγγίξεις το κείμενο. Δοκίμασέ τα όλα στο [demo](demo/).

## thesis

Πτυχιακές και διπλωματικές: Times-συμβατή γραμματοσειρά 12 pt, διάστιχο 1,5,
περιθώριο βιβλιοδεσίας, εξώφυλλο με τα στοιχεία του ιδρύματος.

![Πρότυπο thesis](images/templates/thesis.png)

## academic

Άρθρα, σημειώσεις μαθημάτων και τεχνικές αναφορές σε Computer Modern.

![Πρότυπο academic](images/templates/academic.png)

## novel

Λογοτεχνία: Libertinus Serif, κεφάλαια με ελληνική αρίθμηση, κεφαλίδες με το όνομα του
συγγραφέα και τον τίτλο του κεφαλαίου.

![Πρότυπο novel](images/templates/novel.png)

## classic

Κλασικό βιβλίο: Computer Modern, «ΚΕΦΑΛΑΙΟ ΠΡΩΤΟ», τα κεφάλαια ανοίγουν σε δεξιά σελίδα.

![Πρότυπο classic](images/templates/classic.png)

## sepia

Για ανάγνωση στην οθόνη: ζεστό χρώμα χαρτιού και μελανιού.

![Πρότυπο sepia](images/templates/sepia.png)

## clean

Μοντέρνο sans-serif για οδηγούς, εγχειρίδια και τεκμηρίωση.

![Πρότυπο clean](images/templates/clean.png)

## Δικό σου πρότυπο

Τα πρότυπα είναι ένα κανονικό πακέτο Typst
([`lib.typ`](https://github.com/SpiliosDimakopoulos/greekbook/tree/main/src/greekbook/typst/packages/local/greekbook)).
Με `greekbook build --keep-typst` κρατάς το παραγόμενο `.typ` και συνεχίζεις μόνος
σου στο Typst όπου θέλεις πλήρη έλεγχο.
