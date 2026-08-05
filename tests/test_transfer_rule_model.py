from app.models.transfer_rule import TransferRule

rule = TransferRule(
    from_mode="Train",
    to_mode="Flight",
    minimum_transfer_minutes=90
)

print(rule)