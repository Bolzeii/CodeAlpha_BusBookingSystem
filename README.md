# CodeAlpha_BusBookingSystem

## Project Overview
This project is a high-traffic, scalable, and cloud-native bus ticket booking system developed as part of the CodeAlpha Cloud Computing internship. The system is designed to provide a seamless booking experience for users while ensuring reliability and scalability improvements over traditional booking sites.

## Key Features
* **High-Performance API**: Built using **FastAPI** for fast, asynchronous request handling.
* **Cloud-Native Architecture**: Designed for containerized deployment, ensuring consistency across environments.
* **Reliable & Scalable**: Engineered to handle high traffic through dynamic server provisioning via cloud infrastructure.
* **Data Integrity**: Implements robust logic to prevent ticket loss, theft, and incorrect pricing.

## Live Demo
You can access the live web service here:
**[https://codealpha-busbookingsystem.onrender.com](https://codealpha-busbookingsystem.onrender.com)**

### API Documentation
For testing and interacting with the booking system endpoints, visit the interactive Swagger UI:
**[https://codealpha-busbookingsystem.onrender.com/docs](https://codealpha-busbookingsystem.onrender.com/docs)**

## Tech Stack
* **Backend**: Python, FastAPI
* **Containerization**: Docker
* **Image Registry**: AWS Elastic Container Registry (ECR)
* **Deployment Platform**: Render
* **Source Control**: GitHub

## Deployment Workflow
1. **Development**: Created backend logic using FastAPI.
2. **Containerization**: Packaged the application into a Docker image.
3. **Storage**: Pushed the Docker image to a private **AWS ECR** repository for version-controlled storage.
4. **Deployment**: Integrated the GitHub repository with **Render** for automated CI/CD, allowing for seamless updates whenever new code is pushed.

## License
This project is open-source and available for educational and professional use.
