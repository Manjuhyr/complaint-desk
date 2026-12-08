# from desk.models import Complaint

# good = Complaint(
#     complaint_id="C101",
#     customer_id="SB1001",
#     channel="app",
#     text="Tplease block my card now"
# )

# print(good)

# bad = Complaint(
#     complaint_id="C101",
#     customer_id="1002",
#     channel="fax",
#     text="help"

# )

# print(bad)



from pydantic import ValidationError
from desk.models import Complaint

# Valid complaint
try:
    good = Complaint(
        complaint_id="C101",
        customer_id="SB1001",
        channel="app",
        text="Please block my card now"
    )
    print("Valid complaint:", good)

except ValidationError as e:
    print("Validation error:", e)


# Invalid complaint
try:
    bad = Complaint(
        complaint_id="C101",
        customer_id="1002",
        channel="fax",
        text="help"
    )
    print("Valid complaint:", bad)

except ValidationError as e:
    print("Invalid complaint:")
    print(e)