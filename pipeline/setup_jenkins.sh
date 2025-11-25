echo "###### Welcome to jenkins server automation ########\n"
echo "Please select your options from below:\n"
echo "1. Build and push jenkins image"
echo "2. Run the jenkins container"
echo "3. Do both. Build, push and then run it locally\n"
read -p 'Your choice: ' userchoice

echo "\n"

if [ "$userchoice" -eq '1' ] || [ "$userchoice" -eq '3' ]; then

echo "##### Building jenkins image for stack automation deployment ########"
docker build -t stack-jenkins .

echo "##### Please login to the docker account ########"
docker login -u shubh1917

echo "##### Tagging jenkins image for stack automation app ########"
docker tag stack-jenkins shubh1917/stack-jenkins:latest

echo "##### Pushing jenkins image for stack automation app ########"
docker push shubh1917/stack-jenkins:latest

fi

if [ "$userchoice" -eq '2' ] || [ "$userchoice" -eq '3' ]; then

echo "##### Running jenkins container wearify app automation ########"

docker run -d --name stack_jenkins --restart unless-stopped -v ./stack_jenkins:/var/jenkins_home -p 8080:8080 stack-jenkins

fi