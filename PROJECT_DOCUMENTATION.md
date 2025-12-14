# Resonance Project - Full Documentation

## Project Overview

**Resonance** is a **CV-Job Matching Platform** designed to parse CVs and match job seekers with relevant job opportunities by analyzing skills, experience, and context. The platform streamlines the job search process for both job seekers and employers/recruiters.

---

## Architecture

The project follows a **Microservices Architecture** with:
- **Frontend**: Angular 21 application with TailwindCSS
- **Backend**: Multiple microservices using different technologies
- **Database**: PostgreSQL
- **Gateway**: Spring Cloud Gateway with Netflix Eureka for service discovery

---

## 1. Frontend (Angular Application)

### Technology Stack
- **Framework**: Angular 21.0.0 (latest version)
- **Styling**: TailwindCSS 4.1.12
- **Testing**: Vitest 4.0.8
- **Language**: TypeScript 5.9.2

### Location
`d:\Resonance\Resonance`

### Structure
```
Resonance/
├── src/
│   ├── app/
│   │   ├── app.ts (Main component)
│   │   ├── app.html (Template with Angular default starter content)
│   │   ├── app.css (Component styles)
│   │   ├── app.config.ts (App configuration)
│   │   └── app.routes.ts (Routing configuration)
│   ├── index.html
│   ├── main.ts
│   └── styles.css
├── package.json
├── angular.json
└── tsconfig.json
```

### Current State
- The frontend is currently using **Angular's default starter template**
- Ready for development with TailwindCSS configured
- No custom UI components have been built yet
- Router outlet is configured for future routing

---

## 2. Backend Microservices

### Location
`d:\Resonance\ResonanceBackend`

The backend consists of **6 microservices**:

---

### A. API Gateway Service

- **Technology**: Spring Boot 4.0.0 + Spring Cloud Gateway
- **Language**: Java 21
- **Purpose**: Central entry point for all microservices

#### Features
- Spring Cloud Gateway Server WebMVC
- Netflix Eureka Client for service discovery
- Routes traffic to appropriate microservices

#### Location
`ResonanceBackend/api-gateway/api-gateway/`

---

### B. Authentication Service

- **Technology**: Spring Boot 3.1.4
- **Language**: Java 17
- **Database**: PostgreSQL
- **Authentication**: Supabase (SaaS authentication platform)

#### Key Features
- User signup/signin
- JWT token management
- Token refresh functionality
- Spring Security integration
- Lombok for code simplification

#### API Endpoints
- `POST /auth/signup` - User registration
- `POST /auth/signin` - User login
- `POST /auth/refresh` - Token refresh

#### Dependencies
- Spring Security
- Spring Data JPA
- PostgreSQL driver
- JWT (io.jsonwebtoken 0.11.5)
- OAuth2 Resource Server
- WebFlux for reactive programming

#### Location
`ResonanceBackend/authservice/authservice/`

---

### C. Billing Service

- **Technology**: ASP.NET Core
- **Language**: C# (.NET 9.0)
- **Web Service Type**: SOAP (using SoapCore 1.2.1.11)
- **Purpose**: Handle billing and invoice management for companies

#### Data Model
```csharp
Invoice {
  int Id
  int CompanyId
  decimal Amount
  string Status (default: "Pending")
  DateTime CreatedAt
}
```

#### Database
Entity Framework Core with PostgreSQL (BillingContext)

#### Location
`ResonanceBackend/billing-service/`

> **Note**: Currently has empty implementation files (Program.cs, IBillingService.cs are empty)

---

### D. Contract Service

- **Technology**: Java EE 8 + Apache CXF (SOAP Web Services)
- **Language**: Java 21
- **Deployment**: WAR package for Apache Tomcat 9
- **Web Service Type**: SOAP/WSDL
- **Purpose**: Manage contracts between recruiters and job seekers

#### Key Technologies
- Apache CXF 3.6.2 for JAX-WS implementation
- Spring Framework 5.3.31
- Servlet API 4.0 (Tomcat 9)
- JAX-WS API 2.3.1

#### Location
`ResonanceBackend/contract-service/`

#### Infrastructure
Includes Apache Tomcat 9.0.89 server

---

### E. Job Service

- **Technology**: Node.js + Express
- **Language**: JavaScript
- **Database**: PostgreSQL (via `pg` driver)
- **Purpose**: CRUD operations for job postings

#### API Endpoints
- `GET /api/jobs` - List all jobs
- `POST /api/jobs` - Create new job (Recruiter only)
- `GET /api/jobs/:id` - Get specific job
- `PUT /api/jobs/:id` - Update job
- `DELETE /api/jobs/:id` - Delete job
- `GET /health` - Health check

#### Job Schema
```javascript
{
  id: int,
  title: string,
  description: string,
  skills: array,
  salary: decimal,
  location: string,
  created_at: timestamp
}
```

#### Dependencies
- Express 5.1.0
- PostgreSQL driver (pg 8.16.3)
- CORS support
- dotenv for environment variables
- nodemon for development

#### Location
`ResonanceBackend/job-service/`

---

### F. Auth Service (Alternative)

- **Location**: `ResonanceBackend/auth-service/`
- **Status**: Directory exists but appears to be empty/placeholder

---

## 3. Database Configuration

### Environment Variables
Located at: `.env` (root directory)

```env
PORT=3000
DB_HOST=localhost
DB_PORT=5432
DB_NAME=resonance
DB_USER=admin
DB_PASSWORD=admin123
```

### Database
- **Type**: PostgreSQL 5432
- **Used by**: Auth Service, Job Service, Billing Service

---

## 4. Technology Stack Summary

### Frontend
- Angular 21
- TypeScript 5.9
- TailwindCSS 4.1
- Vitest for testing

### Backend Services

| Service | Technology | Language | Type | Port |
|---------|-----------|----------|------|------|
| API Gateway | Spring Cloud Gateway | Java 21 | REST Gateway | - |
| Auth Service | Spring Boot 3.1.4 | Java 17 | REST API | - |
| Billing Service | ASP.NET Core | C# .NET 9 | SOAP | - |
| Contract Service | Java EE 8 + CXF | Java 21 | SOAP | - |
| Job Service | Node.js + Express | JavaScript | REST API | 3000 |

### Infrastructure
- **Service Discovery**: Netflix Eureka
- **API Gateway**: Spring Cloud Gateway
- **Application Server**: Apache Tomcat 9.0.89 (for Contract Service)
- **Database**: PostgreSQL

---

## 5. Key Features (Planned/Implemented)

### 1. Authentication & Authorization
- User signup/signin via Supabase
- JWT-based authentication
- OAuth2 resource server support

### 2. Job Management
- Create, read, update, delete job postings
- Filter jobs by skills, location, salary
- Job matching algorithm (likely to be implemented)

### 3. CV Parsing (Not yet implemented)
- Parse CV documents
- Extract skills, experience, education
- Match with job requirements

### 4. Billing & Invoicing
- Generate invoices for companies
- Track payment status
- SOAP-based service

### 5. Contract Management
- Manage agreements between parties
- SOAP-based service via CXF

---

## 6. Development Status

### Completed ✅
- Project structure and architecture setup
- Authentication service with Supabase integration
- Job service with full CRUD operations
- API Gateway configuration
- Frontend Angular boilerplate

### In Progress/Incomplete ⚠️
- Billing Service (empty implementation)
- Contract Service (infrastructure ready, no implementation)
- Frontend UI (default Angular template only)
- CV parsing functionality
- Job matching algorithm
- Integration between frontend and backend

---

## 7. Build & Run Commands

### Frontend
```bash
cd Resonance
npm install
ng serve  # Development server at localhost:4200
ng build  # Production build
ng test   # Run tests
```

### Job Service
```bash
cd ResonanceBackend/job-service
npm install
npm run dev  # Development with nodemon
npm start    # Production
```

### Auth Service
```bash
cd ResonanceBackend/authservice/authservice
mvn clean install
mvn spring-boot:run
```

### API Gateway
```bash
cd ResonanceBackend/api-gateway/api-gateway
mvn clean install
mvn spring-boot:run
```

### Contract Service
```bash
cd ResonanceBackend/contract-service
mvn clean package
# Deploy WAR to Tomcat webapps directory
```

### Billing Service
```bash
cd ResonanceBackend/billing-service
dotnet restore
dotnet build
dotnet run
```

---

## 8. Project Goals

The Resonance platform aims to:

1. **Parse CVs** automatically to extract candidate information
2. **Match candidates** with relevant jobs using AI/algorithms
3. **Streamline hiring** for recruiters and companies
4. **Manage contracts** between parties
5. **Handle billing** for premium features or company subscriptions
6. **Provide authentication** and user management

---

## 9. Service Communication Architecture

```
┌─────────────────┐
│   Angular UI    │
│  (Port 4200)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  API Gateway    │
│ (Spring Cloud)  │
└────────┬────────┘
         │
    ┌────┴────┬──────────┬─────────────┬──────────────┐
    │         │          │             │              │
    ▼         ▼          ▼             ▼              ▼
┌────────┐ ┌─────┐  ┌─────────┐  ┌──────────┐  ┌──────────┐
│  Auth  │ │ Job │  │Billing  │  │Contract  │  │ Eureka   │
│Service │ │ Svc │  │ Service │  │ Service  │  │ Server   │
└────┬───┘ └──┬──┘  └────┬────┘  └────┬─────┘  └──────────┘
     │        │          │            │
     └────────┴──────────┴────────────┘
                     │
                     ▼
              ┌──────────────┐
              │  PostgreSQL  │
              │  (Port 5432) │
              └──────────────┘
```

---

## 10. Next Steps for Development

### High Priority
1. **Implement CV Parsing Service**
   - Choose technology (Python with spaCy/NLTK, or Java with Apache Tika)
   - Create extraction algorithms for skills, experience, education
   - Integrate with job matching

2. **Complete Billing Service**
   - Implement BillingService interface
   - Create invoice generation logic
   - Add payment gateway integration

3. **Build Frontend UI**
   - Design job seeker dashboard
   - Create recruiter portal
   - Implement CV upload functionality
   - Build job search and filter interface

4. **Implement Job Matching Algorithm**
   - Define matching criteria and weights
   - Create scoring system
   - Implement recommendation engine

### Medium Priority
5. **Complete Contract Service**
   - Define contract WSDL
   - Implement contract creation/management
   - Add digital signature support

6. **Security Enhancements**
   - Implement role-based access control (RBAC)
   - Add API rate limiting
   - Configure CORS properly
   - Add request validation

7. **Testing**
   - Unit tests for all services
   - Integration tests
   - End-to-end testing

### Low Priority
8. **Documentation**
   - API documentation (Swagger/OpenAPI)
   - Developer guides
   - Deployment documentation

9. **DevOps**
   - Docker containerization
   - Kubernetes orchestration
   - CI/CD pipeline setup
   - Monitoring and logging

---

## 11. File Structure Overview

```
Resonance/
├── .env                              # Environment variables
├── LICENSE                           # License file
├── README.md                         # Basic README
├── Resonance.sln                     # Visual Studio solution
│
├── Resonance/                        # Frontend (Angular)
│   ├── src/
│   ├── package.json
│   ├── angular.json
│   └── tsconfig.json
│
└── ResonanceBackend/                 # Backend services
    ├── api-gateway/                  # Spring Cloud Gateway
    │   └── api-gateway/
    │       ├── src/
    │       └── pom.xml
    │
    ├── authservice/                  # Authentication Service
    │   └── authservice/
    │       ├── src/
    │       └── pom.xml
    │
    ├── billing-service/              # Billing Service (.NET)
    │   ├── Data/
    │   ├── Models/
    │   ├── Services/
    │   ├── Program.cs
    │   └── billing-service.csproj
> **⚠️ Warning**: Some services have incomplete implementations. Before making major changes:
> - Review each service's implementation status
> - Ensure database migrations are in place
> - Test service communication through the API Gateway
> - Configure Eureka service discovery properly

> **📝 Note**: The project uses multiple programming languages and frameworks. Ensure you have the following installed:
> - Node.js (for Job Service and Angular)
> - Java 17+ (for Auth Service and Contract Service)
> - Java 21 (for API Gateway)
> - .NET 9.0 SDK (for Billing Service)
> - PostgreSQL 5432+
> - Apache Maven
> - Angular CLI

---

## 13. Contribution Guidelines

When making changes to this project:

1. **Follow the microservices pattern** - Keep services independent
2. **Use the API Gateway** - All client requests should go through the gateway
3. **Register with Eureka** - New services should register with service discovery
4. **Maintain database independence** - Each service should have its own database schema
5. **Document APIs** - Update API documentation when adding endpoints
6. **Write tests** - Add unit and integration tests for new features
7. **Use environment variables** - Never hardcode sensitive information

---

**Last Updated**: December 14, 2025  
**Version**: 0.0.1-SNAPSHOT
