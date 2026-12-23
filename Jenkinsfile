
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Repository checked out from GitHub'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run Python Tests') {
            steps {
                bat 'python -m pytest -v'
            }
        }
    }
}
