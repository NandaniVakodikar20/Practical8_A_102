pipeline {
    agent any

    stages {

        stage('Clone Code') {
            steps {
                git 'https://github.com/NandaniVakodikar20/Practical8_A_102.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                script {
                    docker.build("myapp")
                }
            }
        }

        stage('Run Container') {
            steps {
                script {
                    docker.image("myapp").run("-p 3000:3000")
                }
            }
        }
    }
}
