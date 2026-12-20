pipeline {
agent any
environment {
    REGISTRY = "localhost:5001"
    IMAGE_NAME = "student-demo-app"
    PATH = "/Users/guntivenkatapuneeth/.docker/bin:${env.PATH}"
}

stages {

    stage('1. Checkout Code') {
        steps {
            checkout scm
        }
    }

    stage('2. Application Build & Test') {
        steps {
            echo "Verifying Python syntax..."
            sh 'python3 -m py_compile app.py'
        }
    }

    stage('3. Build & Tag Docker Image') {
        steps {
            echo "Building Docker image with Build #${env.BUILD_NUMBER} and latest tags..."

            sh """
                docker build -t ${REGISTRY}/${IMAGE_NAME}:${BUILD_NUMBER} -t ${REGISTRY}/${IMAGE_NAME}:latest .
            """
        }
    }

    stage('4. Push Image to Registry') {
        steps {
            echo "Pushing versioned and latest tags to local registry..."

            sh "docker push ${REGISTRY}/${IMAGE_NAME}:${BUILD_NUMBER}"

            sh "docker push ${REGISTRY}/${IMAGE_NAME}:latest"
        }
    }
}

post {
    success {
        echo "Pipeline succeeded! Image ${REGISTRY}/${IMAGE_NAME}:${BUILD_NUMBER} is available locally and in the registry."
    }
}
}
