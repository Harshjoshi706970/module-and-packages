
print('======'*15)
print('Welcom to Multi-Utility Toolkit')
print('======'*15)

print("Choose an option:")

while True:

    print('1. Datetime and Time oprations ')
    print('2. Methematical oprations')
    print('3. Random Data Generation')
    print('4. Generate Unique Identifiers(UUID)')
    print('5. File oprations(Custom module)')
    print('6. Explore Module Attribuites')
    print('7. Exit')

    option=int(input('Enter your option'))

    match option:
        case 1:#Datetime and Time oprations
            import Date_and_Time
            Date_and_Time.Current_date_time() 
        case 2:#Methematical oprations
            import math_module
            math_module.math_opration()
        case 3:#Random Data Generation
            import Rendom_genr
            Rendom_genr.ren_module()
        case 4:#Generate Unique Identifiers(UUID)
            import uuid
            print(uuid.uuid1)
        case 5:#File oprations(Custom module)
            import File_opration
            File_opration.F_opration()
        case 6:#Explore Module Attribuites
            print("Explore Module Attributes:\n")
            module_name = input("Enter module name to explore: ")

            try:
                module = __import__(module_name)
                attributes = dir(module)

                print(f"\nAvailable Attributes in {module_name} module:")
                print(attributes)
                print("\n========================\n")

            except ModuleNotFoundError:
                print("Error: Module not found!")
        case 7:#Exit
            break
        case _:
            print("Enter valid choice")

