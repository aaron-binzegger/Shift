Shift v0.1:
Übersicht von allen Trainings und Spielen.
    - Datum
    - Dauer
    - Pulsverlauf Diagramm 
    - Maximalpuls (gemessen)
    - Durchschnittspuls
    - Zeit in verschiedenen Puls Zonen (berechned durch Edwards Messfehler berücksichtigen)
    - Belastungswert 
Zahlen möglichst verständlich Darstellen 

Ist-Stand:
    - OAuth2
    - Registrierung
    - Exercises-Abruf
    - Pulsdaten extrahieren und in Liste von int speichern

Plan:
Datenbank aufsetzem:
Fertig wenn Trainingsdaten abgeholt und in eine Datenbank eingetragen und ersichlich sind. 
Daten holen + Speichern 
Daten aus Datenbank holen verarbeiten 
Dartstellen im Frontend 

Datenbank:
id 
datum + start_time
"heart_rate":{"average":148,"maximum":200}
calories":1448
heart_rate_zones (5 verschiedene)
    index (0-4)
    lower_limit
    upperlimit 
heart_rate_date -> 1 pro s 