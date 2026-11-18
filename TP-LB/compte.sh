#!/bin/bash
for i in $(seq 500); do curl -s localhost:83; done > resultat.txt
echo "Hello 1 : $(grep -c 'Hello 1' resultat.txt)"
echo "Hello 2 : $(grep -c 'Hello 2' resultat.txt)"
