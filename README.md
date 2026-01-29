OPD Token Allocation System – Documentation
1. Prioritization Logic

Patients can get tokens from different sources.
Each source is given a priority value.

Lower number means higher priority.

Type	Priority
Emergency	1
Paid	    2
Follow-up	3
Online	    4
Walk-in 	5

Priority is decided when the token is created

Priority value is stored in the token table

Emergency tokens are always allowed, even if the slot is full

Other patients must wait or are rejected if the slot is full

2. Edge Cases
Slot Full

If slot is full and patient is not emergency, token is rejected

If patient is emergency, token is still created

Token Cancellation

Cancelled tokens are marked as cancelled

Token numbers are not reassigned

Empty token numbers are allowed

No-show

Patient is marked as no_show

Token is not reused automatically

Emergency Patient

Emergency patient can exceed slot capacity

Doctor handles emergency manually

Token Gaps

If a token is cancelled, numbering is not changed

This keeps the system simple

3. Failure Handling
Invalid Token ID

If token does not exist, system returns an error message

Invalid Input Data

Missing or wrong input fields are rejected by serializer validation

Invalid Slot or Doctor

If slot or doctor ID is invalid, request fails

Overbooking

Slot capacity is checked before creating a token

Hard limit is enforced except for emergency cases

4. Design Choice

Logic is kept simple

No token reshuffling

Doctor has manual control

System is easy to understand and maintain