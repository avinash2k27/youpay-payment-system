pipeline {
    agent any

    environment {
        APP_NAME     = 'youpay'
        IMAGE_NAME   = 'youpay:latest'
        DOCKER_IMAGE = 'your-dockerhub-username/youpay:latest'
        EC2_HOST     = 'your-ec2-ip-or-host'
        EC2_USER     = 'ec2-user'
    }

    stages {

        stage('Checkout') {
            steps {
                cleanWs()
                checkout scm
            }
        }

        stage('Install & Test') {
            steps {
                sh '''
                python3 -m venv .venv
                .venv/bin/pip install -r requirements.txt
                .venv/bin/pytest --junitxml=test-results.xml
                '''
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'test-results.xml'
                }
            }
        }

        stage('Docker Build') {
            steps {
                sh "docker build -t ${IMAGE_NAME} ."
                sh "docker tag ${IMAGE_NAME} ${DOCKER_IMAGE}"
            }
        }

        stage('Push Docker Image') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USERNAME',
                    passwordVariable: 'DOCKER_PASSWORD'
                )]) {
                    sh '''
                    echo $DOCKER_PASSWORD | docker login -u $DOCKER_USERNAME --password-stdin
                    docker push $DOCKER_IMAGE
                    '''
                }
            }
        }

        stage('Deploy to AWS EC2') {
            steps {
                sshagent(credentials: ['aws-ec2-key']) {
                    sh """
                    ssh -o StrictHostKeyChecking=no ${EC2_USER}@${EC2_HOST} '
                    docker stop ${APP_NAME} || true
                    docker rm ${APP_NAME} || true
                    docker pull ${DOCKER_IMAGE}
                    docker run -d --name ${APP_NAME} -p 8080:8080 ${DOCKER_IMAGE}
                    '
                    """
                }
            }
        }

    }

    post {
        success {
            echo 'Pipeline completed! YouPay running on port 8080.'
        }
        failure {
            echo 'Pipeline failed. Check logs above.'
        }
    }
}
