import pandas as pd


def dashboard_summary(file_path):
    # Read the correct sheet
    df = pd.read_excel(file_path, sheet_name="Consolidated_MIS")

    summary = {
        "total_units": int(len(df)),
        "total_projects": int(df["Project"].nunique()),
        "total_developers": int(df["Developer"].nunique()),

        "available_units": int(
            df["Status"]
            .astype(str)
            .str.lower()
            .eq("available")
            .sum()
        ),

        "booked_units": int(
            df["Status"]
            .astype(str)
            .str.lower()
            .eq("booked")
            .sum()
        ),

        "cancelled_units": int(
            df["Status"]
            .astype(str)
            .str.lower()
            .eq("cancelled")
            .sum()
        ),

        "total_saleable_area": float(
            df["Saleable_Area_SqFt"].fillna(0).sum()
        ),

        "total_booking_value": float(
            df["Booking_Value_INR"].fillna(0).sum()
        ),

        "payment_received": float(
            df["Payment_Received_INR"].fillna(0).sum()
        ),

        "outstanding_amount": float(
            df["Outstanding_INR"].fillna(0).sum()
        )
    }

    return summary