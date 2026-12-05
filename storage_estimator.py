# collect user inputs
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies=int(input("Enter number of backup copies: "))

# calculate storage and ideal transfer time
total_mb = file_count * average_size_mb
total_mb = round(total_mb, 2)
total_gb = total_mb / 1024
total_gb = round(total_gb, 2)
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_seconds = round(transfer_seconds, 2)
transfer_minutes = transfer_seconds / 60
transfer_minutes = round(transfer_minutes, 2)
total_storage_with_backups_mb=total_mb*(number_of_backup_copies+1)
total_storage_with_backups_mb=round(total_storage_with_backups_mb, 2)
total_storage_with_backups_gb=total_storage_with_backups_mb/1024
total_storage_with_backups_gb=round(total_storage_with_backups_gb, 2)

 #display calculated results
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Total storage with backups (MB): ",total_storage_with_backups_mb)
print("Total storage with backups (GB): ",total_storage_with_backups_gb)

# this was made by Rameen Arjmand