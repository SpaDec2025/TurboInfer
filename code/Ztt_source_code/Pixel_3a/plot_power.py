import csv
import matplotlib.pyplot as plt


def calculate_average(file_name, start_index, end_index):
    try:
        with open(file_name, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            rows = list(reader)
            if len(rows) > 0:
                power_data = [float(x) for x in rows[0]]
            else:
                raise ValueError("CSV file is empty or has no valid rows.")

        
        if start_index < 0 or end_index > len(power_data) or start_index > end_index:
            raise IndexError("Invalid index range.")

        
        selected_data = power_data[start_index:end_index]

        
        average = sum(selected_data) / len(selected_data)
        print(f"Average of data from index {start_index} to {end_index} is: {average:.2f}")
        return average

    except FileNotFoundError:
        print("Error: File not found.")
    except ValueError as ve:
        print(f"Error: {ve}")
    except IndexError as ie:
        print(f"Error: {ie}")


file_name = './power_oneplus8_gemma.csv'

power_data = []

with open(file_name, 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    rows = list(reader)
    if len(rows) > 0:
        power_data = [float(x) for x in rows[0]]


if not power_data:
    print("Error: No power data found in the file.")
    exit()


plt.figure(figsize=(10, 6))
plt.plot(range(len(power_data)), power_data, label='Power (mW)', color='blue', linewidth=2)


plt.title('Power Data Over Time', fontsize=14)
plt.xlabel('Sample Index', fontsize=12)
plt.ylabel('Power (mW)', fontsize=12)
plt.grid(True)


plt.legend()


plt.tight_layout()
#plt.savefig('power_plot.png')
plt.show()


file_name = './power_oneplus8_gemma.csv'
start_index = 0
end_index = 232
calculate_average(file_name, start_index, end_index)
