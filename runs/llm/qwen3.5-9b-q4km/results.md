> **Incomplete:** no converted set or predictions for: doorplate-suite, geocode-dev, libpostal-us, senzing-us, usaddress-tests. Scores use the parts present, weights renormalized; they are not the Parser Score of the formula.

## Record accuracy by part (coarse track, 95% Wilson interval)

| Set / part | Role | Records | No parser right | doorplate | usaddress | libpostal | llm | llm_fewshot |
|---|---|---|---|---|---|---|---|---|
| golden / hard | scored | 556 | 11 | 92.4 (89.9 to 94.4) | 88.5 (85.6 to 90.9) | 70.9 (67.0 to 74.5) | 72.7 (68.8 to 76.2) | 72.3 (68.4 to 75.9) |
| golden / hard/ambiguous | one door, several readings (flagged in blind labeling) | 14 | 3 | 57.1 (32.6 to 78.6) | 78.6 (52.4 to 92.4) | 57.1 (32.6 to 78.6) | 57.1 (32.6 to 78.6) | 50.0 (26.8 to 73.2) |
| golden / hard/doubtful | doubtful label (the Parser Score is also shown with these records in) | 17 | 8 | 29.4 (13.3 to 53.1) | 35.3 (17.3 to 58.7) | 23.5 (9.6 to 47.3) | 35.3 (17.3 to 58.7) | 35.3 (17.3 to 58.7) |
| golden / hard/multi_address | several doors: fields checked, no single door (flagged in blind labeling) | 11 | 0 | 100.0 (74.1 to 100.0) | 90.9 (62.3 to 98.4) | 90.9 (62.3 to 98.4) | 81.8 (52.3 to 94.9) | 72.7 (43.4 to 90.3) |
| golden / hard/non_address | not an address (flagged in blind labeling) | 13 | 0 | 100.0 (77.2 to 100.0) | 30.8 (12.7 to 57.6) | 15.4 (4.3 to 42.2) | 92.3 (66.7 to 98.6) | 100.0 (77.2 to 100.0) |
| golden / nightmare | scored | 226 | 19 | 73.0 (66.9 to 78.4) | 51.3 (44.8 to 57.8) | 54.0 (47.5 to 60.4) | 49.6 (43.1 to 56.0) | 50.0 (43.5 to 56.5) |
| golden / nightmare/ambiguous | one door, several readings (flagged in blind labeling) | 7 | 0 | 42.9 (15.8 to 75.0) | 57.1 (25.0 to 84.2) | 57.1 (25.0 to 84.2) | 42.9 (15.8 to 75.0) | 42.9 (15.8 to 75.0) |
| golden / nightmare/doubtful | doubtful label (the Parser Score is also shown with these records in) | 8 | 1 | 37.5 (13.7 to 69.4) | 25.0 (7.1 to 59.1) | 50.0 (21.5 to 78.5) | 37.5 (13.7 to 69.4) | 37.5 (13.7 to 69.4) |
| golden / nightmare/intersection | a corner, no door (flagged in blind labeling) | 4 | 0 | 25.0 (4.6 to 69.9) | 75.0 (30.1 to 95.4) | 0.0 (0.0 to 49.0) | 100.0 (51.0 to 100.0) | 25.0 (4.6 to 69.9) |
| golden / nightmare/multi_address | several doors: fields checked, no single door (flagged in blind labeling) | 13 | 2 | 38.5 (17.7 to 64.5) | 23.1 (8.2 to 50.3) | 53.8 (29.1 to 76.8) | 61.5 (35.5 to 82.3) | 38.5 (17.7 to 64.5) |
| golden / nightmare/non_address | not an address (flagged in blind labeling) | 2 | 1 | 50.0 (9.5 to 90.5) | 50.0 (9.5 to 90.5) | 0.0 (0.0 to 65.8) | 0.0 (0.0 to 65.8) | 0.0 (0.0 to 65.8) |
| golden / normal | scored | 1,568 | 36 | 96.0 (94.9 to 96.8) | 94.6 (93.4 to 95.7) | 92.8 (91.4 to 94.0) | 87.6 (85.9 to 89.2) | 88.3 (86.6 to 89.8) |

No parser right is a count only: it never drops or moves a record.

## Records reported apart from scored parts (marked when over 15% of the part)

| Set / part | In the score | Reported apart | Share apart |
|---|---|---|---|
| golden / hard | 556 | ambiguous 14, doubtful 17, multi_address 11, non_address 13 | 9.0% |
| golden / nightmare | 226 | ambiguous 7, doubtful 8, intersection 4, multi_address 13, non_address 2 | 13.1% |

## Field F1 by coarse field (micro over each set's scored parts and parts reported apart)

| Set / part | Field | doorplate | usaddress | libpostal | llm | llm_fewshot |
|---|---|---|---|---|---|---|
| golden / hard | city | 99.6 | 98.1 | 96.5 | 97.4 | 96.4 |
| golden / hard | house_number | 97.2 | 96.3 | 90.0 | 87.8 | 90.3 |
| golden / hard | po_box | 92.3 | 81.1 | 45.7 | 70.3 | 78.8 |
| golden / hard | postal_code | 99.3 | 99.3 | 98.8 | 99.8 | 99.5 |
| golden / hard | route | 94.0 | 93.5 | 0.0 | 64.9 | 76.5 |
| golden / hard | state | 98.6 | 98.2 | 99.0 | 99.5 | 97.3 |
| golden / hard | street | 94.0 | 92.3 | 78.4 | 92.3 | 90.2 |
| golden / hard | unit | 92.6 | 87.9 | 61.3 | 76.1 | 78.8 |
| golden / hard/ambiguous | city | 85.7 | 92.9 | 88.9 | 85.7 | 88.9 |
| golden / hard/ambiguous | house_number | 100.0 | 95.7 | 90.9 | 83.3 | 83.3 |
| golden / hard/ambiguous | po_box | 85.7 | 80.0 | 50.0 | 85.7 | 85.7 |
| golden / hard/ambiguous | postal_code | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / hard/ambiguous | route | 0.0 | - | 0.0 | 66.7 | 0.0 |
| golden / hard/ambiguous | state | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / hard/ambiguous | street | 78.3 | 88.9 | 53.8 | 69.2 | 75.0 |
| golden / hard/ambiguous | unit | 66.7 | 66.7 | 66.7 | 0.0 | 0.0 |
| golden / hard/doubtful | city | 70.6 | 74.3 | 66.7 | 66.7 | 68.8 |
| golden / hard/doubtful | house_number | 100.0 | 100.0 | 94.1 | 94.1 | 100.0 |
| golden / hard/doubtful | po_box | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 |
| golden / hard/doubtful | postal_code | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / hard/doubtful | route | 0.0 | 0.0 | - | 0.0 | 0.0 |
| golden / hard/doubtful | state | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / hard/doubtful | street | 78.8 | 78.8 | 64.7 | 80.0 | 75.0 |
| golden / hard/doubtful | unit | 18.2 | 16.7 | 18.2 | 20.0 | 42.9 |
| golden / hard/multi_address | city | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / hard/multi_address | house_number | 100.0 | 100.0 | 100.0 | 90.0 | 95.2 |
| golden / hard/multi_address | po_box | 100.0 | 95.2 | 95.2 | 100.0 | 90.9 |
| golden / hard/multi_address | postal_code | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / hard/multi_address | state | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / hard/multi_address | street | 100.0 | 100.0 | 95.7 | 100.0 | 95.2 |
| golden / hard/multi_address | unit | - | 0.0 | - | - | - |
| golden / hard/non_address | city | 100.0 | 92.3 | 91.7 | 96.0 | 100.0 |
| golden / hard/non_address | po_box | 100.0 | 0.0 | 0.0 | 100.0 | 100.0 |
| golden / hard/non_address | postal_code | 100.0 | 100.0 | 91.7 | 100.0 | 100.0 |
| golden / hard/non_address | state | 100.0 | 100.0 | 91.7 | 100.0 | 100.0 |
| golden / hard/non_address | street | 0.0 | - | 0.0 | - | - |
| golden / nightmare | city | 97.8 | 96.9 | 91.7 | 95.1 | 98.2 |
| golden / nightmare | house_number | 96.1 | 88.5 | 84.1 | 81.2 | 82.4 |
| golden / nightmare | po_box | 94.1 | 30.3 | 17.1 | 75.0 | 80.0 |
| golden / nightmare | postal_code | 97.3 | 99.1 | 94.4 | 97.1 | 96.9 |
| golden / nightmare | route | 60.0 | 19.5 | 0.0 | 43.5 | 47.1 |
| golden / nightmare | state | 100.0 | 99.3 | 93.7 | 99.3 | 99.6 |
| golden / nightmare | street | 87.4 | 72.1 | 69.5 | 76.9 | 75.0 |
| golden / nightmare | unit | 69.3 | 41.2 | 64.5 | 46.8 | 59.8 |
| golden / nightmare/ambiguous | city | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/ambiguous | house_number | 100.0 | 100.0 | 88.9 | 80.0 | 100.0 |
| golden / nightmare/ambiguous | postal_code | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/ambiguous | route | 0.0 | - | - | 0.0 | 0.0 |
| golden / nightmare/ambiguous | state | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/ambiguous | street | 54.5 | 66.7 | 71.4 | 54.5 | 60.0 |
| golden / nightmare/ambiguous | unit | 25.0 | 28.6 | 66.7 | 0.0 | 0.0 |
| golden / nightmare/doubtful | city | 93.3 | 100.0 | 93.3 | 100.0 | 93.3 |
| golden / nightmare/doubtful | house_number | 92.3 | 72.7 | 76.9 | 92.3 | 92.3 |
| golden / nightmare/doubtful | po_box | 0.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/doubtful | postal_code | 93.3 | 93.3 | 93.3 | 93.3 | 93.3 |
| golden / nightmare/doubtful | route | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| golden / nightmare/doubtful | state | 100.0 | 100.0 | 93.3 | 100.0 | 100.0 |
| golden / nightmare/doubtful | street | 80.0 | 22.2 | 50.0 | 44.4 | 75.0 |
| golden / nightmare/doubtful | unit | 57.1 | 0.0 | 66.7 | 40.0 | 40.0 |
| golden / nightmare/intersection | city | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/intersection | house_number | 100.0 | 80.0 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/intersection | postal_code | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/intersection | route | 0.0 | - | 0.0 | - | 0.0 |
| golden / nightmare/intersection | state | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/intersection | street | 66.7 | 93.3 | 0.0 | 100.0 | 66.7 |
| golden / nightmare/multi_address | city | 100.0 | 96.3 | 96.0 | 100.0 | 96.0 |
| golden / nightmare/multi_address | house_number | 40.0 | 34.8 | 61.5 | 55.2 | 38.5 |
| golden / nightmare/multi_address | postal_code | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/multi_address | state | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/multi_address | street | 92.3 | 57.1 | 53.8 | 100.0 | 96.0 |
| golden / nightmare/multi_address | unit | 66.7 | 28.6 | 100.0 | 100.0 | 100.0 |
| golden / nightmare/non_address | city | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 |
| golden / nightmare/non_address | po_box | - | 0.0 | 0.0 | - | - |
| golden / nightmare/non_address | postal_code | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 |
| golden / nightmare/non_address | route | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| golden / nightmare/non_address | state | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 |
| golden / nightmare/non_address | street | 0.0 | - | 0.0 | - | - |
| golden / nightmare/non_address | unit | 100.0 | 66.7 | 0.0 | 0.0 | 0.0 |
| golden / normal | city | 99.5 | 98.7 | 98.9 | 98.3 | 98.4 |
| golden / normal | house_number | 99.9 | 99.7 | 98.6 | 98.2 | 99.1 |
| golden / normal | po_box | 100.0 | 99.5 | 98.9 | 66.3 | 93.0 |
| golden / normal | postal_code | 100.0 | 100.0 | 99.9 | 99.8 | 100.0 |
| golden / normal | route | - | - | - | 0.0 | 14.3 |
| golden / normal | state | 99.9 | 99.6 | 99.9 | 99.8 | 99.9 |
| golden / normal | street | 98.4 | 97.8 | 94.9 | 94.5 | 94.6 |
| golden / normal | unit | 86.7 | 84.2 | 82.3 | 78.8 | 79.3 |

## Fine track (reported apart; every gold leaf label counts for every parser; gold fully fine-labeled)

| Set / part | Records | doorplate record accuracy | usaddress record accuracy | libpostal record accuracy | llm record accuracy | llm_fewshot record accuracy |
|---|---|---|---|---|---|---|
| golden / hard | 556 of 556 | 66.2 | 58.5 | 0.4 | 52.3 | 53.1 |
| golden / hard/ambiguous | 14 of 14 | 50.0 | 50.0 | 7.1 | 28.6 | 21.4 |
| golden / hard/doubtful | 17 of 17 | 23.5 | 23.5 | 0.0 | 11.8 | 17.6 |
| golden / hard/multi_address | 11 of 11 | 100.0 | 90.9 | 0.0 | 81.8 | 63.6 |
| golden / hard/non_address | 13 of 13 | 100.0 | 30.8 | 15.4 | 92.3 | 100.0 |
| golden / nightmare | 226 of 226 | 62.4 | 43.4 | 0.0 | 36.7 | 38.9 |
| golden / nightmare/ambiguous | 7 of 7 | 42.9 | 42.9 | 0.0 | 42.9 | 42.9 |
| golden / nightmare/doubtful | 8 of 8 | 25.0 | 25.0 | 0.0 | 37.5 | 37.5 |
| golden / nightmare/intersection | 4 of 4 | 0.0 | 0.0 | 0.0 | 25.0 | 0.0 |
| golden / nightmare/multi_address | 13 of 13 | 38.5 | 23.1 | 0.0 | 61.5 | 30.8 |
| golden / nightmare/non_address | 2 of 2 | 50.0 | 50.0 | 0.0 | 0.0 | 0.0 |
| golden / normal | 1,568 of 1,568 | 95.5 | 94.1 | 0.0 | 76.4 | 78.2 |
- doorplate produces these fine labels: building_name, city, country, house_number_prefix, house_number_suffix, house_number_value, po_box_type, po_box_value, postal_code, recipient, route_box_type, route_box_value, route_type, route_value, state, street_name, street_post_direction, street_post_type, street_pre_direction, street_pre_type, unit_type, unit_value. A field it labels only as a whole counts as a miss here.
- usaddress produces these fine labels: building_name, city, country, house_number_prefix, house_number_suffix, house_number_value, po_box_type, po_box_value, postal_code, recipient, route_box_type, route_box_value, route_type, route_value, state, street_name, street_post_direction, street_post_type, street_pre_direction, street_pre_type, unit_type, unit_value. A field it labels only as a whole counts as a miss here.
- libpostal produces these fine labels: building_name, city, country, postal_code, state. A field it labels only as a whole counts as a miss here.
- llm produces these fine labels: building_name, city, country, house_number_prefix, house_number_suffix, house_number_value, po_box_type, po_box_value, postal_code, recipient, route_box_type, route_box_value, route_type, route_value, state, street_name, street_post_direction, street_post_type, street_pre_direction, street_pre_type, unit_type, unit_value. A field it labels only as a whole counts as a miss here.
- llm_fewshot produces these fine labels: building_name, city, country, house_number_prefix, house_number_suffix, house_number_value, po_box_type, po_box_value, postal_code, recipient, route_box_type, route_box_value, route_type, route_value, state, street_name, street_post_direction, street_post_type, street_pre_direction, street_pre_type, unit_type, unit_value. A field it labels only as a whole counts as a miss here.

Per fine label F1 is in `results.json` (`fine_f1`).

## Parser Score

Parts used: golden/normal, golden/hard, golden/nightmare. Bootstrap: 1000 resamples, seed 20261113.

| Parser | Parser Score (95% interval) | Field F1 score (95% interval) |
|---|---|---|
| doorplate | 87.1 (85.0 to 89.3) | 96.8 (96.2 to 97.3) |
| usaddress | 78.2 (75.7 to 80.8) | 94.0 (93.2 to 94.7) |
| libpostal | 72.5 (70.0 to 75.1) | 90.4 (89.3 to 91.4) |
| llm | 69.9 (67.3 to 72.6) | 92.5 (91.7 to 93.2) |
| llm_fewshot | 70.2 (67.6 to 72.9) | 93.2 (92.6 to 93.9) |

## Sensitivity (Parser Score)

| Weights | doorplate | usaddress | libpostal | llm | llm_fewshot |
|---|---|---|---|---|---|
| formula weights | 87.1 | 78.2 | 72.5 | 69.9 | 70.2 | ranking: doorplate > usaddress > libpostal > llm_fewshot > llm |
| equal weights | 87.1 | 78.2 | 72.5 | 69.9 | 70.2 | ranking: doorplate > usaddress > libpostal > llm_fewshot > llm |
| with the doubtful records | 86.1 | 77.3 | 72.0 | 69.4 | 69.7 | ranking: doorplate > usaddress > libpostal > llm_fewshot > llm |
