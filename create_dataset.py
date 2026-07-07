# import pandas as pd
# rows=[
# ("AI/ML Engineer","AI","Develop ML models using Python, TensorFlow, Scikit-learn, SQL, Git. Experience with NLP, model deployment, Docker, AWS is preferred."),
# ("Machine Learning Engineer","AI","Build, train and optimize ML models. Skills: Python, Scikit-learn, Pandas, NumPy, TensorFlow, Git."),
# ("Data Scientist","Data Science","Analyze data, build predictive models. Skills: Python, SQL, Statistics, Pandas, Machine Learning, Visualization."),
# ("Data Analyst","Analytics","Analyze business data using SQL, Excel, Power BI, Tableau and Python."),
# ("Python Developer","Software","Develop backend applications using Python, Flask or FastAPI, SQL, Git."),
# ("Backend Developer","Software","Build REST APIs using Java or Python, Spring Boot/FastAPI, SQL, Docker."),
# ("Frontend Developer","Software","Develop responsive UI using HTML, CSS, JavaScript, React."),
# ("Full Stack Developer","Software","Develop frontend and backend using React, Node.js, SQL, Git."),
# ("DevOps Engineer","DevOps","Manage CI/CD, Docker, Kubernetes, Linux, AWS, GitHub Actions."),
# ("Cloud Engineer","Cloud","Deploy cloud infrastructure using AWS, Azure, Linux, Docker, Terraform."),
# ("NLP Engineer","AI","Build NLP solutions using Python, Transformers, spaCy, NLTK, TensorFlow."),
# ("Computer Vision Engineer","AI","Develop CV models using Python, OpenCV, PyTorch, TensorFlow."),
# ("Deep Learning Engineer","AI","Design neural networks using TensorFlow, Keras, PyTorch, CNN, LSTM."),
# ("MLOps Engineer","AI","Deploy ML pipelines using Docker, Kubernetes, MLflow, AWS, Git."),
# ("Business Intelligence Developer","Analytics","Create dashboards using Power BI, SQL, DAX, Excel."),
# ("Java Developer","Software","Develop applications using Java, Spring Boot, Hibernate, MySQL."),
# ("Android Developer","Mobile","Build Android apps using Kotlin/Java, Android Studio, REST APIs."),
# ("Software Engineer","Software","Develop scalable software using Python or Java, Git, SQL, problem solving."),
# ("Data Engineer","Data Engineering","Build ETL pipelines using Python, SQL, Spark, Airflow."),
# ("AI Research Engineer","AI","Research and implement deep learning models using Python, TensorFlow, PyTorch.")
# ]
# df=pd.DataFrame(rows,columns=["Job_Title","Category","Description"])
# path="/AI RESUME ANALYZER/datasets/job_description.csv"
# df.to_csv(path,index=False)
# print(path)

from openpyxl import Workbook

skills = [
"Python","Java","C++","JavaScript","TypeScript","SQL","NoSQL","HTML","CSS","React","Angular","Vue.js",
"Node.js","Express.js","Flask","FastAPI","Django","Spring Boot","Hibernate",
"Git","GitHub","Linux","Windows","Bash","Docker","Kubernetes","Jenkins","GitHub Actions","CI/CD",
"AWS","Azure","Google Cloud","Terraform",
"Pandas","NumPy","Matplotlib","Plotly","Seaborn","Scikit-learn","XGBoost","LightGBM",
"Machine Learning","Deep Learning","Artificial Intelligence","Data Science","Statistics",
"TensorFlow","Keras","PyTorch",
"Natural Language Processing","NLTK","spaCy","Transformers","LLM","Prompt Engineering","RAG","LangChain","FAISS","ChromaDB",
"Computer Vision","OpenCV","CNN","RNN","LSTM","GRU","Attention","Transformer","Encoder-Decoder","Seq2Seq",
"Feature Engineering","Model Evaluation","Cross Validation","Hyperparameter Tuning","Classification","Regression","Clustering",
"Power BI","Tableau","Excel",
"MySQL","PostgreSQL","MongoDB","Redis",
"REST API","GraphQL","Microservices",
"Data Structures","Algorithms","OOP","System Design",
"Airflow","Spark","Hadoop","Kafka","ETL",
"MLflow","Model Deployment","Model Monitoring",
"Communication","Problem Solving","Teamwork","Agile","Scrum"
]

wb=Workbook()
ws=wb.active
ws.title="Skills"
ws.append(["Skill"])
for s in sorted(set(skills)):
    ws.append([s])

path="/AI RESUME ANALYZER/datasets/skills.csv"
# save as csv
import csv
with open(path,"w",newline="",encoding="utf-8") as f:
    writer=csv.writer(f)
    writer.writerow(["Skill"])
    for s in sorted(set(skills)):
        writer.writerow([s])

print(path)
