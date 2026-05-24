pipeline {
    agent any

    stages {

        stage('Install Dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }

        stage('Run Model') {
            steps {
                sh 'python train_model.py'
            }
        }

    }
}