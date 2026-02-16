Task 1: Read a File and Handle Errors
In this program, we use try and except function so that if the file doesn't exist we don't get an error.
Now, we open the file in read mode and read each line using the "readline()" function.
As each line contains "\n", so we apply "r.strip()" on each line and print each line.
Now if the file is not present the exception will occur and it will print the following statement: "Error: The file 'sample.txt' was not found.".


Task 2: Write and Append Data to a File
In this program, firstly we apply the input function for writing the first line.
We then open the file in write mode and write text1 in the "output.txt" file and use "\n" to end the line.
Then, we print "Data successfully written to output.txt.".
Now we apply another input function to append a line.
Now, as the file already exists, so we open the file in append mode and write "text2" in it.
Then, we print "Data successfully appended.".
Then, we print "Final content of output.txt.".
At last, we open the file in the read mode and print each line using for loop and the readlines() function.