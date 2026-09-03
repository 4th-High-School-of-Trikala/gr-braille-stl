# Greek text to Greek Braille STL converter / Μετατροπέας ελληνικού κειμένου σε STL με κώδικα Μπράιγ

## Installation / Εγκατάσταση

1) Κατεβάστε την Python 3
2) (Προαιρετικό) Φτιάξτε ένα venv ώστε να μην γεμίσετε το global environment το υπολογιστή σας με προγράμματα που δεν θέλετε
3) `python3 -m pip install -r requirements.txt`
4) Είστε έτοιμοι

## Usage / Χρήση

```txt
$ python3 src/main.py  --help
usage: GRBrailleSTL [-h] [-r RADIUS] [--height HEIGHT] text dest

Ένα απλό πρόγραμμα μετατροπής κειμένου σε κώδικα Μπράιγ σε STL

positional arguments:
  text                  Το κείμενο που θέλετε να μεταφραστεί
  dest                  Η τοποθεσία του αρχείου εξόδου

options:
  -h, --help            show this help message and exit
  -r RADIUS, --radius RADIUS
                        Η ακτίνα των κουκίδων
  --height HEIGHT       Το συνολικό ύψος του STL μοντέλου
```

# Known issues / limitations - Γνωστά προβλήματα / περιορισμοί

- Το πρόγραμμα δέχεται ένα περιορισμένο εύρος χαρακτήρων, ελληνικών κυρίως.
- Πιθανόν να υπάρχει προβλήματα με τα dependencies σε πιο πρόσφατες εκδόσεις της Python. Στην μηχανή μου (Debian 12) τρέχει μια χαρά με την Python 3.11.2.
- Το πρόγραμμα μπορεί να πάρει μερικά λεπτά μέχρι να ολοκληρώσει την εργασία του και τα STL αρχεία που παράγονται μπορεί να είναι αρκετά δεκάδες megabyte σε μέγεθος.

## License / Άδεια χρήσης

[GNU General Public License v3.0](LICENSE.md)
