# U-001g.02 · Does any sequence of legal inverse moves lead home?

## Prediction before testing

A graph grown from one site using only splits can reverse its
own history if it remembers it. The [local inverse test](inverse.md)
uses no memory. Does any sequence of allowed contractions return
that graph to a singleton?

Check all connected labeled graphs through six sites. For each
one recursively compute the set of terminal **sizes** after
exhausting legal contractions. A terminal size one proves
reachability by pure splits. Predict that at least one such graph
can also terminate above size one. Give the smallest explicit
witness if it exists. Check the two sequences directly by
enumerating reverse splits without the shortcut. A negative
search leaves larger sizes open. No stochastic rates or seeds.
