import json
import csv
import os
import streamlit as st

def create_region_file(json_file_path, csv_file_path, countries_json_path, year):
    try:
        # Load the countries data for region mapping
        with open(countries_json_path, 'r', encoding='utf-8') as countries_file:
            countries_data = json.load(countries_file)
        country_code_map = {country["id"]: country.get("Code2", "") for country in countries_data}
        country_code_map["606"] = "EAEU"  # Special mapping for 606
        country_code_map["546"] = "CIS"   # Special mapping for 546

        # Load the JSON data
        with open(json_file_path, 'r', encoding='utf-8') as json_file:
            data = json.load(json_file)

        # Ensure the data is a list
        if not isinstance(data, list):
            st.error("Invalid JSON structure: Expected a list of records.")
            return

        if not data:
            st.warning(f"Region data not found", icon="⚠️")
            return

        # Separate records into main and summary rows
        main_records = [record for record in data if record.get("RowType") != "S"]
        summary_records = [record for record in data if record.get("RowType") == "S"]

        # Add the "Region" field and map country_id to Code2 for main records
        for record in main_records:
            record["Region"] = country_code_map.get(record.get("country_id", ""), "")

        # Sort main records by ID and country_id
        main_records.sort(key=lambda x: (x.get("country_id", ""), x.get("month_id", ""), x.get("ID", "")))

        # Add the "Region" field for summary records
        for record in summary_records:
            record["Region"] = country_code_map.get(record.get("country_id", ""), "")

        # Create the CSV file
        with open(csv_file_path, 'w', encoding='utf-8-sig', newline='') as csv_file:
            # Define column headers
            headers = ["Month", "Year", "Region", "HS Code", "Title", "Quantity", "Value", "Accu Quantity", "Accu Value", "Share"]
            
            # Create CSV writer
            writer = csv.DictWriter(csv_file, fieldnames=headers)

            # Write the header
            writer.writeheader()

            # Write the main data rows with mapped fields
            for record in main_records:
                writer.writerow({
                    "Month": record.get("month_name", ""),
                    "Year": year,
                    "Region": record.get("Region", ""),
                    "HS Code": f"'{str(record.get('ID', ''))}",
                    "Title": record.get("ProductName", ""),
                    "Quantity": record.get("QuantityMonth", ""),
                    "Value": record.get("ValueMonth", ""),
                    "Accu Quantity": record.get("Quantity", ""),
                    "Accu Value": record.get("Value", ""),
                    "Share": record.get("Share", ""),
                })

            # Append the summary rows at the end
            for record in summary_records:
                writer.writerow({
                    "Month": record.get("month_name", ""),
                    "Year": year,
                    "Region": record.get("Region", ""),
                    "HS Code": f"{str(record.get('ID', ''))}",
                    "Title": record.get("ProductName", ""),
                    "Quantity": record.get("QuantityMonth", ""),
                    "Value": record.get("ValueMonth", ""),
                    "Accu Quantity": record.get("Quantity", ""),
                    "Accu Value": record.get("Value", ""),
                    "Share": record.get("Share", ""),
                })

        print(f"CSV file created successfully at: {csv_file_path}")
        return True
    except Exception as e:
        st.error(f"An error occurred while creating the CSV file: {e}")
        return False


def create_countries_file(json_file_path, csv_file_path, countries_json_path, year):
    try:
        # Load the countries data for region mapping
        with open(countries_json_path, 'r', encoding='utf-8') as countries_file:
            countries_data = json.load(countries_file)
        country_code_map = {country["id"]: country.get("Code2", "") for country in countries_data}
        country_code_map["606"] = "EAEU"  # Special mapping for 606
        country_code_map["546"] = "CIS"   # Special mapping for 546

        # Load the JSON data
        with open(json_file_path, 'r', encoding='utf-8') as json_file:
            data = json.load(json_file)

        # Ensure the data is a list
        if not isinstance(data, list):
            st.error("Invalid JSON structure: Expected a list of records.")
            return

        if not data:
            st.warning(f"Countries data not found", icon="⚠️")
            return

        # Separate records into two lists: `main_records` and `summary_records`
        main_records = [record for record in data if record.get("RowType") != "S"]
        summary_records = [record for record in data if record.get("RowType") == "S"]

        # Add the "Region" field and map country_id to Code2 for main records
        for record in main_records:
            record["Region"] = country_code_map.get(record.get("country_id", ""), "")

        # Sort main records by ID and country_id
        main_records.sort(key=lambda x: (x.get("country_id", ""), x.get("month_id", ""), x.get("ID", "")))

        # Add the "Region" field for summary records
        for record in summary_records:
            record["Region"] = country_code_map.get(record.get("country_id", ""), "")

        # Create the CSV file
        with open(csv_file_path, 'w', encoding='utf-8-sig', newline='') as csv_file:
            # Define column headers
            headers = ["Month", "Year", "Country", "Im/Ex", "HS Code", "Title", "AgriQuantity", "AgriValue", "Sum AgriQuantity", "Sum AgriValue", "Share"]
            
            # Create CSV writer
            writer = csv.DictWriter(csv_file, fieldnames=headers)

            # Write the header
            writer.writeheader()

            # Write the main data rows with mapped fields
            for record in main_records:
                writer.writerow({
                    "Month": record.get("month_name", ""),
                    "Year": year,
                    "Country": record.get("Region", ""),
                    "Im/Ex": 'Export',
                    "HS Code": f"'{str(record.get('ID', ''))}",  # Ensure HS Code is treated as a string
                    "Title": record.get("ProductName", ""),
                    "AgriQuantity": record.get("QuantityMonth", ""),
                    "AgriValue": record.get("ValueMonth", ""),
                    "Sum AgriQuantity": record.get("Quantity", ""),
                    "Sum AgriValue": record.get("Value", ""),
                    "Share": record.get("Share", ""),
                })

            # Append the summary rows at the end
            for record in summary_records:
                writer.writerow({
                    "Month": record.get("month_name", ""),
                    "Year": year,
                    "Country": record.get("Region", ""),
                    "Im/Ex": 'Export',
                    "HS Code": f"{str(record.get('ID', ''))}",  # Ensure HS Code is treated as a string
                    "Title": record.get("ProductName", ""),
                    "AgriQuantity": record.get("QuantityMonth", ""),
                    "AgriValue": record.get("ValueMonth", ""),
                    "Sum AgriQuantity": record.get("Quantity", ""),
                    "Sum AgriValue": record.get("Value", ""),
                    "Share": record.get("Share", ""),
                })

        print(f"CSV file created successfully at: {csv_file_path}")
        return True
    except Exception as e:
        st.error(f"An error occurred while creating the CSV file: {e}")
        return False

def create_e03_countries_file(json_file_path, csv_file_path, countries_json_path, lang, year, currency, year_period):
    try:
        # Load the countries data for region mapping
        with open(countries_json_path, 'r', encoding='utf-8') as countries_file:
            countries_data = json.load(countries_file)
        country_code_map = {country["id"]: country.get("Code2", "") for country in countries_data}
        country_code_map["606"] = "EAEU"  # Special mapping for 606
        country_code_map["546"] = "CIS"   # Special mapping for 546

        # Load the JSON data
        with open(json_file_path, 'r', encoding='utf-8') as json_file:
            data = json.load(json_file)

        # Ensure the data is a list
        if not isinstance(data, list):
            st.error("Invalid JSON structure: Expected a list of records.")
            return

        if not data:
            st.warning(f"Countries data not found", icon="⚠️")
            return

        # Separate records into two lists: `main_records` and `summary_records`
        main_records = [record for record in data if record.get("RowType") != "S"]
        summary_records = [record for record in data if record.get("RowType") == "S"]

        # Add the "Region" field and map country_id to Code2 for main records
        for record in main_records:
            record["Region"] = country_code_map.get(record.get("country_id", ""), "")

        # Sort main records by ID and country_id
        main_records.sort(key=lambda x: (x.get("country_id", ""), x.get("comcode", ""), x.get("Value0Month", "")), reverse=True)

        # Add the "Region" field for summary records
        for record in summary_records:
            record["Region"] = country_code_map.get(record.get("country_id", ""), "")

        value_prefix = "Value" if lang == "en" else "มูลค่า"
        parts = year_period.split("(", maxsplit=1)
        year_period = parts[0].strip()  # '2567'
        months = f"({parts[1]}" if len(parts) > 1 else "" 
        year_period = f"{months}"


        # Create the CSV file
        with open(csv_file_path, 'w', encoding='utf-8-sig', newline='') as csv_file:
            # Define column headers
            headers = ["Country", "Year", "Category", "Product",
                       f"{value_prefix}{int(year) - 2}", f"{value_prefix}{int(year) - 1}", f"{value_prefix}{year_period}{int(year) - 1}", f"{value_prefix}{year_period}{int(year)}", 
                       f"%GrowthYoY{int(year) - 2}", f"%GrowthYoY{int(year) - 1}", f"%Growth{year_period}{int(year) - 1}", f"%Growth{year_period}{int(year)}", 
                       f"%Share{int(year) - 2}", f"%Share{int(year) - 1}", f"%Share{year_period}{int(year) - 1}", f"%Share{year_period}{int(year)}"]
            # Create CSV writer
            writer = csv.DictWriter(csv_file, fieldnames=headers)

            # Write the header
            writer.writeheader()

            # Write the main data rows with mapped fields
            for record in main_records:
                writer.writerow({
                    "Country": record.get("Region", ""),
                    "Year": year,
                    "Category": record.get("comcode", "")[10:],  # Ensure 'Category' is retrieved correctly
                    "Product": record.get("ProductName", ""),
                    # f"{value_prefix}{int(year) - 4}": record.get("Value4", ""),
                    # f"{value_prefix}{int(year) - 3}": record.get("Value3", ""),
                    f"{value_prefix}{int(year) - 2}": record.get("Value2", ""),
                    f"{value_prefix}{int(year) - 1}": record.get("Value1", ""),
                    f"{value_prefix}{year_period}{int(year) - 1}": record.get("Value1Month", ""),
                    f"{value_prefix}{year_period}{int(year)}": record.get("Value0Month", ""),
                    f"%GrowthYoY{int(year) - 2}": record.get(f"Growth2", ""),
                    f"%GrowthYoY{int(year) - 1}": record.get(f"Growth1", ""),
                    f"%Growth{year_period}{int(year) - 1}": record.get(f"Growth1Month", ""),
                    f"%Growth{year_period}{int(year)}": record.get(f"Growth0Month", ""),
                    f"%Share{int(year) - 2}": record.get(f"Share2", ""),
                    f"%Share{int(year) - 1}": record.get(f"Share1", ""),
                    f"%Share{year_period}{int(year) - 1}": record.get(f"Share1Month", ""),
                    f"%Share{year_period}{int(year)}": record.get(f"Share0Month", ""),
                })

        print(f"CSV file created successfully at: {csv_file_path}")
        return True
    except Exception as e:
        st.error(f"An error occurred while creating the CSV file: {e}")
        return False

def create_e03_month_countries_file(json_file_path, csv_file_path, countries_json_path, year, start_month, end_month, currency, lang="th"):
    try:
        # Load the countries data for region mapping
        with open(countries_json_path, 'r', encoding='utf-8') as countries_file:
            countries_data = json.load(countries_file)
        country_code_map = {country["id"]: country.get("Code2", "") for country in countries_data}
        country_code_map["606"] = "EAEU"  # Special mapping for 606
        country_code_map["546"] = "CIS"   # Special mapping for 546

        # Load the JSON data
        with open(json_file_path, 'r', encoding='utf-8') as json_file:
            data = json.load(json_file)

        # Ensure the data is a list
        if not isinstance(data, list):
            st.error("Invalid JSON structure: Expected a list of records.")
            return

        if not data:
            st.warning(f"Countries data not found", icon="⚠️")
            return

        # Separate records into two lists: `main_records` and `summary_records`
        main_records = [record for record in data if record.get("RowType") != "S"]
        summary_records = [record for record in data if record.get("RowType") == "S"]

        # Add the "Region" field and map country_id to Code2 for main records
        for record in main_records:
            record["Region"] = country_code_map.get(record.get("country_id", ""), "")

        # Sort main records by ID and country_id
        main_records.sort(key=lambda x: (x.get("country_id", ""), x.get("comcode", "")), reverse=True)

        # Add the "Region" field for summary records
        for record in summary_records:
            record["Region"] = country_code_map.get(record.get("country_id", ""), "")

        value_prefix = "Value" if lang == "en" else "มูลค่า"

        # Create the CSV file
        with open(csv_file_path, 'w', encoding='utf-8-sig', newline='') as csv_file:
            months = [
                {"id": i + 1, "text": name_th if lang == "th" else name}
                for i, (name, name_th) in enumerate(
                    zip(
                        ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                        ["ม.ค", "ก.พ", "มี.ค", "เม.ย", "พ.ค", "มิ.ย", "ก.ค", "ส.ค", "ก.ย", "ต.ค", "พ.ย", "ธ.ค"],
                    )
                )
            ]
            selected_months = [month["text"] for month in months if start_month <= month["id"] <= end_month]
            headers = ["Country", "Year", "Month", "Category", "Product", f"{value_prefix}", "Growth", "Share"]

            # Create the CSV file
            with open(csv_file_path, "w", encoding="utf-8-sig", newline="") as csv_file:
                writer = csv.DictWriter(csv_file, fieldnames=headers)

                # Write the header
                writer.writeheader()

                # Write the main data rows
                for record in main_records:
                    for idx, month in enumerate(selected_months, start=start_month):
                        row = {
                            "Country": record.get("Region", ""),
                            "Year": year,
                            "Month": month,
                            "Category": record.get("comcode", "")[10:],  # Extract Category from comcode
                            "Product": record.get("ProductName", ""),
                            f"{value_prefix}": record.get(f"Value{idx}", ""),
                            "Growth": record.get(f"Growth{idx}", ""),
                            "Share": record.get(f"Share{idx}", ""),
                        }
                        writer.writerow(row)



        print(f"CSV file created successfully at: {csv_file_path}")
        return True
    except Exception as e:
        st.error(f"An error occurred while creating the CSV file: {e}")
        return False