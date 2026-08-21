"""
Solution for: parking_cost
"""

```python
import math

def parkingCost(entryTime: str, exitTime: str, ratePerHour: int, firstHourRate: int) -> int:
    """
    Calculates the total parking cost based on entry and exit times and rates.

    The first hour (or any fraction thereof) is charged at firstHourRate.
    Subsequent hours (or any fraction thereof) are charged at ratePerHour.

    Args:
        entryTime (str): The entry time in "HH:MM" 24-hour format.
        exitTime (str): The exit time in "HH:MM" 24-hour format.
        ratePerHour (int): The rate for subsequent hours.
        firstHourRate (int): The rate for the first hour.

    Returns:
        int: The total parking cost.

    Time Complexity: O(1)
        The operations involve parsing fixed-format strings, basic arithmetic,
        and a call to `math.ceil`, all of which take constant time regardless
        of the input values (within the given constraints).

    Space Complexity: O(1)
        A constant amount of memory is used for variables, irrespective of the input.
    """

    # Helper function to convert "HH:MM" string to total minutes from midnight.
    def time_to_minutes(time_str: str) -> int:
        hours, minutes = map(int, time_str.split(':'))
        return hours * 60 + minutes

    # Convert entry and exit times to total minutes from midnight.
    entry_total_minutes = time_to_minutes(entryTime)
    exit_total_minutes = time_to_minutes(exitTime)

    # Calculate the total duration in minutes.
    # Constraints ensure exitTime is always after entryTime, so duration_minutes will be positive.
    duration_minutes = exit_total_minutes - entry_total_minutes

    total_cost = 0

    # Apply the billing logic:
    # The first hour (or any fraction thereof) is charged at firstHourRate.
    if duration_minutes <= 60:
        total_cost = firstHourRate
    else:
        # If duration is more than 1 hour:
        # 1. Charge for the first hour.
        total_cost = firstHourRate
        
        # 2. Calculate remaining minutes after the first hour.
        remaining_minutes = duration_minutes - 60
        
        # 3. Calculate additional hours, rounding up for any fraction thereof.
        #    Example: 1 minute remaining -> 1 additional hour
        #             60 minutes remaining -> 1 additional hour
        #             61 minutes remaining -> 2 additional hours
        additional_hours = math.ceil(remaining_minutes / 60)
        
        # 4. Add the cost for subsequent hours.
        total_cost += additional_hours * ratePerHour

    return total_cost

```