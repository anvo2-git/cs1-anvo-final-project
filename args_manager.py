import argparse
import regex as re
from datetime import datetime, timedelta
def validate_name(user_input):
    '''
    Check that the user input is not a number (so "your string" would work, and so would '3', but not 3)
    '''

    try:
        float(user_input)
        raise argparse.ArgumentTypeError(f'Invalid input. Task name cannot be a number')
    except ValueError:
        return user_input

def next_weekday(day):
    '''
    Takes a string day of the week, finds the next occurrence of that weekday and converts it to a datetime object
    '''
    day_dict = {'monday': 0, 'tuesday': 1, 'wednesday': 2, 'thursday': 3, 'friday': 4, 'saturday': 5, 'sunday': 6}
    day_as_num = day_dict.get(day.lower())
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    today_as_num = today.weekday()
    #Mod 7 because days
    days_until_next = (day_as_num - today_as_num) % 7
    #If is 0, then assume user wants it to be due same day next week
    if days_until_next == 0:
        days_until_next = 7
    
    return today + timedelta(days_until_next)

def validate_date(user_input):
    '''

    '''
    print(user_input)
    pattern = re.compile(r'^(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|(?:[1-9]|1[0-2])\/(?:[1-9]|[12]\d|3[01])\/\d{4})$', re.IGNORECASE)
    match = re.search(pattern, user_input)
    if match:
        print('matched')
        #Convert to datetime. Note that any weird user input here will be handled by datetime
        if '/' in match[0]:
            dt_object = datetime.strptime(match[0], '%m/%d/%Y')
        #in this case it is a day of the week
        else:
            dt_object = next_weekday(match[0])
        return dt_object
    else:
        print('unmatched')
        raise argparse.ArgumentTypeError('Invalid input. --due must be mm/dd/yyyy or a weekday')


def argument_parser(args= None):
    '''
    Instantiates the argument parser with subparsers for each relevant functionality of the task manager
    '''

    parser = argparse.ArgumentParser(
        description="Command line task manager that can handle add, query, done, delete, report"
)

    subparsers = parser.add_subparsers(dest='function', required=True, help='Main functionality. Options are add, query, list (to print \
                                       all to-do tasks, done (to remove a task from list and query), delete (to delete a task from the system), report (print all tasks)'

    )

    #Add functionality
    add_parser = subparsers.add_parser('add', help='Add a new record (requires --name, which must be enclosed in "", \
                                       --priority is optional and defaulted at 1, \
                                        --due takes days of the week, mm/dd/yyyy ).' )
    
    # Required arguments for 'add'
    add_parser.add_argument(
        '--name', 
        type=validate_name, 
        required=str, 
        help='Required. Name of the task. If contains spaces then has to be enclosed in "". Cannot be a single number.'
    )
    add_parser.add_argument(
        '--priority', 
        type=int, 
        required=False, 
        help='Optional and defaulted at 1 (lowest). Priority must be 1 2 or 3'
    )

    add_parser.add_argument(
        '--due',
        type=validate_date,
        required=False,
        help='Optional, default to be None. Must a weekday (Mon or Monday) or mm/dd/yyyy'
    )

    #Report functionality
    report_parser = subparsers.add_parser('report', help='Shows every task, including completed ones' )

    #Delete
    delete_parser = subparsers.add_parser('delete', help='Delete a task. Takes a task ID as an input.' )
    delete_parser.add_argument('task_id', type=int, help = 'Task ID')

    #Done
    done_parser = subparsers.add_parser('done', help='Marks a task as completed and records the current datetime. The task will not show up in list or query, only in report' )
    done_parser.add_argument('task_id', type=int, help = 'Task ID')

    #List
    list_parser = subparsers.add_parser('list', help='Shows todo tasks.' )

    #Query
    query_parser = subparsers.add_parser('query', help='Lookup todo tasks based on their name' )
    query_parser.add_argument('query', type=str, nargs = '+', help = 'Queried term, separated by spaces')
    return parser

if __name__ == '__main__':
    parser = argument_parser()
    args = parser.parse_args()
    try:
        float(args.name)
        raise argparse.ArgumentTypeError(f'Invalid task name. Cannot be a bare number')
    except ValueError:
        pass

    print(args)

