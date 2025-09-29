#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)
from collections import namedtuple


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if not s:
        return []
    liste = []
    n = 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            n += 1
        else:
            liste.append((s[i-1], n))
            n = 1
    liste.append((s[-1], n))
    return liste


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    
    if not s:
        return []
    for i in range(1, len(s)):
        if s[i] != s[i-1]:
            return [(s[0], i)] + artcode_r(s[i:])
    return [(s[0], len(s))]


#### Fonction principale


def main():
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
