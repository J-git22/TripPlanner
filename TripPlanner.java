package free;

import java.util.Scanner;

public class TripPlanner {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        // Task 1: Welcome & greeting
        System.out.println("Welcome to TripPlanner!");
        System.out.print("Enter your name: ");
        String name = scanner.nextLine();
        System.out.println("Hello, " + name + "! Let's plan your road trip.");

        // Task 2: Get trip data
        System.out.print("Enter distance to drive (km): ");
        int distance = scanner.nextInt();

        System.out.print("Enter your car's speed (mph): ");
        double carSpeed = scanner.nextDouble();

        System.out.print("Enter fuel efficiency (MPG): ");
        double fuelEfficiency = scanner.nextDouble();

        System.out.print("Enter gas price per gallon ($): ");
        double gasPrice = scanner.nextDouble();

        // Task 3: Calculations
        // Convert km to miles (1 km = 0.621371 miles)
        double distanceInMiles = distance * 0.621371;

        double totalFuelNeeded = distanceInMiles / fuelEfficiency;
        double totalTripCost = totalFuelNeeded * gasPrice;

        // Use the user's car speed instead of a fixed speed
        double timeInHours = distanceInMiles / carSpeed;
        int hours = (int) timeInHours;
        int minutes = (int) ((timeInHours - hours) * 60);

        // Task 4: Formatted output
        System.out.println("\n---- Trip Summary for " + name + " ----" +
            "\n\tDistance:\t\t" + distance + " km (" + distanceInMiles + " miles)" +
            "\n\tCar Speed:\t\t" + carSpeed + " mph" +
            "\n\tFuel Efficiency:\t" + fuelEfficiency + " MPG" +
            "\n\tGas Price:\t\t$" + gasPrice + " per gallon" +
            "\n\tFuel Needed:\t\t" + totalFuelNeeded + " gallons" +
            "\n\tTotal Trip Cost:\t$" + totalTripCost +
            "\n\tEstimated Drive Time:\t" + hours + " hours and " + minutes + " minutes");

        scanner.close();
    }
}