
#include <iostream>
using namespace std;

int main()
{
    int choice, hours;
    float rate, total;
    string vehicleNumber;

    cout << "PARKING MANAGEMENT SYSTEM" << endl;

    cout << "Enter Vehicle Number: ";
    cin >> vehicleNumber;

    cout << "1. Two-wheeler" << endl;
    cout << "2. Four-wheeler" << endl;
    cout << "3. Heavy vehicle" << endl;

    cout << "Enter vehicle type: ";
    cin >> choice;

    cout << "Enter parking duration in hours: ";
    cin >> hours;

    switch(choice)
    {
        case 1:
            rate = 20;
            cout << "Vehicle Type: Two-wheeler" << endl;
            break;

        case 2:
            rate = 50;
            cout << "Vehicle Type: Four-wheeler" << endl;
            break;

        case 3:
            rate = 100;
            cout << "Vehicle Type: Heavy vehicle" << endl;
            break;

        default:
            cout << "Invalid vehicle type!";
            return 0;
    }

    total = rate * hours;

    cout << "\n----- PARKING RECEIPT -----" << endl;
    cout << "Vehicle Number: " << vehicleNumber << endl;
    cout << "Parking Duration: " << hours << " hours" << endl;
    cout << "Total Parking Fee: Rs. " << total << endl;

    return 0;
}