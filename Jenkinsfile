pipeline {
    agent any

    options {
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    triggers{
	pollSCM('H/5 * * * *')
    }

    stages {
        stage('拉取代码') {
            steps {
                checkout scm
            }
        }

        stage('安装依赖') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('运行测试') {
            steps {
                sh '''
                    . .venv/bin/activate
                    pytest --junitxml=report.xml
                '''
            }
        }
	stage('部署测试环境') {
   		 when {
       			 branch 'main'
   		 }
   		 steps {
        		echo '只有 main 分支才部署'
    		 }
	}

        stage('归档测试报告') {
            steps {
                archiveArtifacts artifacts: 'report.xml',
                                 allowEmptyArchive: true
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'report.xml'
        }
        failure {
            echo '测试失败，本次构建标记为红色'
        }
        success {
            echo '测试通过，本次构建标记为绿色'
        }
    }
}

