# OWNER METADATA
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/rabin-mishra-3782ba214/"

# AWS Services List (Exactly 365+ items)
AWS_SERVICES = [
    {
        "id": 1,
        "name": "EC2",
        "full_name": "Amazon Elastic Compute Cloud",
        "category": "Compute",
        "difficulty": "beginner",
        "description": "Amazon Elastic Compute Cloud provides secure, resizable compute capacity in the cloud.",
        "use_cases": [
            "Hosting standard web applications",
            "Running production database instances",
            "Testing and developing software"
        ],
        "related_services": [
            "EBS",
            "VPC",
            "ELB"
        ]
    },
    {
        "id": 2,
        "name": "Lambda",
        "full_name": "AWS Lambda",
        "category": "Compute",
        "difficulty": "intermediate",
        "description": "AWS Lambda lets you run code without provisioning or managing servers.",
        "use_cases": [
            "Processing file uploads to S3",
            "Building serverless API backends",
            "Automating cron-like system tasks"
        ],
        "related_services": [
            "API Gateway",
            "S3",
            "DynamoDB"
        ]
    },
    {
        "id": 3,
        "name": "Lightsail",
        "full_name": "Amazon Lightsail",
        "category": "Compute",
        "difficulty": "beginner",
        "description": "Amazon Lightsail offers easy-to-use virtual private server instances and databases.",
        "use_cases": [
            "Hosting simple WordPress blogs",
            "Deploying small e-commerce shops",
            "Setting up test environments"
        ],
        "related_services": [
            "Route 53",
            "S3",
            "RDS"
        ]
    },
    {
        "id": 4,
        "name": "Batch",
        "full_name": "AWS Batch",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS Batch plans, schedules, and executes batch computing workloads across AWS services.",
        "use_cases": [
            "Running genome sequencing analysis",
            "Processing large financial models",
            "Transcoding media files in batches"
        ],
        "related_services": [
            "ECS",
            "ECR",
            "S3"
        ]
    },
    {
        "id": 5,
        "name": "Elastic Beanstalk",
        "full_name": "AWS Elastic Beanstalk",
        "category": "Compute",
        "difficulty": "beginner",
        "description": "AWS Elastic Beanstalk is an easy-to-use service for deploying and scaling web applications.",
        "use_cases": [
            "Deploying Java or Python web apps",
            "Auto-scaling web API endpoints",
            "Running Node.js application instances"
        ],
        "related_services": [
            "RDS",
            "ELB",
            "Auto Scaling"
        ]
    },
    {
        "id": 6,
        "name": "Fargate",
        "full_name": "AWS Fargate",
        "category": "Compute",
        "difficulty": "intermediate",
        "description": "AWS Fargate is a serverless compute engine for containers.",
        "use_cases": [
            "Running microservices without server management",
            "Running scheduled container tasks",
            "Scaling web services on ECS"
        ],
        "related_services": [
            "ECS",
            "EKS",
            "ECR"
        ]
    },
    {
        "id": 7,
        "name": "App Runner",
        "full_name": "AWS App Runner",
        "category": "Compute",
        "difficulty": "beginner",
        "description": "AWS App Runner makes it easy for developers to quickly deploy containerized web apps.",
        "use_cases": [
            "Deploying containerized API backends",
            "Hosting frontend React applications",
            "Continuous deployment from GitHub"
        ],
        "related_services": [
            "ECR",
            "VPC",
            "RDS"
        ]
    },
    {
        "id": 8,
        "name": "Outposts",
        "full_name": "AWS Outposts",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS Outposts delivers AWS infrastructure and services to virtually any on-premises location.",
        "use_cases": [
            "Running low-latency local workloads",
            "Processing local data for compliance",
            "Hosting local database instances"
        ],
        "related_services": [
            "VPC",
            "EC2",
            "EBS"
        ]
    },
    {
        "id": 9,
        "name": "Wavelength",
        "full_name": "AWS Wavelength",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS Wavelength delivers ultra-low latency applications for 5G devices.",
        "use_cases": [
            "Building real-time mobile gaming apps",
            "Streaming live video with low latency",
            "Connected vehicle application hosting"
        ],
        "related_services": [
            "VPC",
            "EC2",
            "Carrier Gateway"
        ]
    },
    {
        "id": 10,
        "name": "Local Zones",
        "full_name": "AWS Local Zones",
        "category": "Compute",
        "difficulty": "intermediate",
        "description": "AWS Local Zones place compute, storage, and database services close to large population areas.",
        "use_cases": [
            "Running real-time financial trading apps",
            "Serving low-latency media content",
            "Multiplayer game server hosting"
        ],
        "related_services": [
            "VPC",
            "EC2",
            "EBS"
        ]
    },
    {
        "id": 11,
        "name": "Nitro Enclaves",
        "full_name": "AWS Nitro Enclaves",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS Nitro Enclaves allows customers to isolate compute environments to protect sensitive data.",
        "use_cases": [
            "Processing highly confidential patient files",
            "Running cryptographic key operations",
            "Handling sensitive financial credentials"
        ],
        "related_services": [
            "EC2",
            "KMS",
            "IAM"
        ]
    },
    {
        "id": 12,
        "name": "EC2 Image Builder",
        "full_name": "Amazon EC2 Image Builder",
        "category": "Compute",
        "difficulty": "intermediate",
        "description": "Amazon EC2 Image Builder simplifies the creation and maintenance of secure machine images.",
        "use_cases": [
            "Automating golden AMI creation",
            "Patching operating system templates",
            "Enforcing security baselines on images"
        ],
        "related_services": [
            "EC2",
            "S3",
            "Systems Manager"
        ]
    },
    {
        "id": 13,
        "name": "EC2 Auto Scaling",
        "full_name": "Amazon EC2 Auto Scaling",
        "category": "Compute",
        "difficulty": "beginner",
        "description": "Amazon EC2 Auto Scaling helps maintain application availability by adding or removing EC2 instances.",
        "use_cases": [
            "Handling sudden traffic spikes",
            "Replacing unhealthy server instances automatically",
            "Reducing costs during low traffic"
        ],
        "related_services": [
            "EC2",
            "ELB",
            "CloudWatch"
        ]
    },
    {
        "id": 14,
        "name": "Elastic Inference",
        "full_name": "Amazon Elastic Inference",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "Amazon Elastic Inference allows you to attach GPU-powered inference acceleration to EC2.",
        "use_cases": [
            "Running deep learning image classification",
            "Accelerating NLP models at low cost",
            "Optimizing model hosting budgets"
        ],
        "related_services": [
            "EC2",
            "SageMaker",
            "ECS"
        ]
    },
    {
        "id": 15,
        "name": "Inferentia Chips",
        "full_name": "AWS Inferentia",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS Inferentia chips are custom designed by AWS to deliver high performance ML inference.",
        "use_cases": [
            "Hosting large language models",
            "Accelerating text-to-speech services",
            "Powering real-time search recommendations"
        ],
        "related_services": [
            "EC2",
            "SageMaker",
            "EKS"
        ]
    },
    {
        "id": 16,
        "name": "Graviton Instances",
        "full_name": "AWS Graviton Instances",
        "category": "Compute",
        "difficulty": "intermediate",
        "description": "AWS Graviton instances are custom-built ARM-based processors delivering great price performance.",
        "use_cases": [
            "Running scale-out web workloads",
            "Optimizing open-source database clusters",
            "Reducing energy consumption of compute"
        ],
        "related_services": [
            "EC2",
            "RDS",
            "ECS"
        ]
    },
    {
        "id": 17,
        "name": "Spot Instances",
        "full_name": "Amazon EC2 Spot Instances",
        "category": "Compute",
        "difficulty": "intermediate",
        "description": "Amazon EC2 Spot Instances let you take advantage of unused EC2 capacity at steep discounts.",
        "use_cases": [
            "Running flexible batch processing",
            "Powering stateless background worker fleets",
            "Scaling test and staging servers"
        ],
        "related_services": [
            "EC2",
            "Auto Scaling",
            "Batch"
        ]
    },
    {
        "id": 18,
        "name": "Reserved Instances",
        "full_name": "Amazon EC2 Reserved Instances",
        "category": "Compute",
        "difficulty": "beginner",
        "description": "Amazon EC2 Reserved Instances provide a significant discount compared to On-Demand pricing.",
        "use_cases": [
            "Budgeting steady-state server capacity",
            "Securing capacity reservations in specific zones",
            "Reducing long-term infrastructure costs"
        ],
        "related_services": [
            "EC2",
            "Billing",
            "Savings Plans"
        ]
    },
    {
        "id": 19,
        "name": "Savings Plans",
        "full_name": "AWS Savings Plans",
        "category": "Compute",
        "difficulty": "beginner",
        "description": "AWS Savings Plans offer low prices in exchange for a commitment to a consistent amount of usage.",
        "use_cases": [
            "Reducing compute costs across EC2 and Lambda",
            "Consolidating savings across organization accounts",
            "Automating compute cost optimization"
        ],
        "related_services": [
            "EC2",
            "Lambda",
            "Fargate"
        ]
    },
    {
        "id": 20,
        "name": "Dedicated Hosts",
        "full_name": "Amazon EC2 Dedicated Hosts",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "Amazon EC2 Dedicated Hosts are physical servers dedicated for your use.",
        "use_cases": [
            "Meeting strict regulatory compliance policies",
            "Using existing per-core software licenses",
            "Ensuring physical isolation of workloads"
        ],
        "related_services": [
            "EC2",
            "Config",
            "License Manager"
        ]
    },
    {
        "id": 21,
        "name": "Capacity Reservations",
        "full_name": "Amazon EC2 Capacity Reservations",
        "category": "Compute",
        "difficulty": "intermediate",
        "description": "Amazon EC2 Capacity Reservations allow you to reserve compute capacity in a specific Availability Zone.",
        "use_cases": [
            "Ensuring compute resources for disaster recovery",
            "Securing capacity for business-critical events",
            "Managing zone-specific resource allocations"
        ],
        "related_services": [
            "EC2",
            "Auto Scaling",
            "Savings Plans"
        ]
    },
    {
        "id": 22,
        "name": "HPC Clusters",
        "full_name": "AWS HPC Clusters",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS High Performance Computing clusters enable fast data processing for demanding workloads.",
        "use_cases": [
            "Running weather forecasting simulations",
            "Executing molecular dynamics computation",
            "Simulating aerodynamic flow designs"
        ],
        "related_services": [
            "EC2",
            "ParallelCluster",
            "EFS"
        ]
    },
    {
        "id": 23,
        "name": "ParallelCluster",
        "full_name": "AWS ParallelCluster",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS ParallelCluster is an AWS-supported open-source cluster management tool.",
        "use_cases": [
            "Deploying cluster environments dynamically",
            "Managing high-performance computing schedulers",
            "Scaling storage with Lustre filesystems"
        ],
        "related_services": [
            "EC2",
            "FSx for Lustre",
            "Batch"
        ]
    },
    {
        "id": 24,
        "name": "SimSpace Weaver",
        "full_name": "AWS SimSpace Weaver",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS SimSpace Weaver lets you build and run spatial simulations at massive scale.",
        "use_cases": [
            "Simulating traffic patterns in city planning",
            "Running massive crowd evacuation simulations",
            "Modeling physical spaces in detail"
        ],
        "related_services": [
            "EC2",
            "S3",
            "CloudWatch"
        ]
    },
    {
        "id": 25,
        "name": "Deadline Cloud",
        "full_name": "AWS Deadline Cloud",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS Deadline Cloud helps scale computer graphics rendering pipelines.",
        "use_cases": [
            "Rendering 3D computer animation movies",
            "Processing visual effects for television",
            "Managing render queues for designers"
        ],
        "related_services": [
            "EC2",
            "S3",
            "EFS"
        ]
    },
    {
        "id": 26,
        "name": "EC2 Fleet",
        "full_name": "Amazon EC2 Fleet",
        "category": "Compute",
        "difficulty": "intermediate",
        "description": "Amazon EC2 Fleet simplifies launching compute capacity across different purchase models.",
        "use_cases": [
            "Mixing On-Demand and Spot instances easily",
            "Provisioning diverse server types at scale",
            "Optimizing compute resource availability"
        ],
        "related_services": [
            "EC2",
            "Auto Scaling",
            "Spot Instances"
        ]
    },
    {
        "id": 27,
        "name": "EC2 Launch Templates",
        "full_name": "Amazon EC2 Launch Templates",
        "category": "Compute",
        "difficulty": "beginner",
        "description": "Amazon EC2 Launch Templates store instance configuration parameters to streamline instance launches.",
        "use_cases": [
            "Standardizing server configuration details",
            "Simplifying auto scaling group setups",
            "Enforcing uniform tag structures"
        ],
        "related_services": [
            "EC2",
            "Auto Scaling",
            "IAM"
        ]
    },
    {
        "id": 28,
        "name": "EC2 Placement Groups",
        "full_name": "Amazon EC2 Placement Groups",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "Amazon EC2 Placement Groups influence the placement of interdependent EC2 instances.",
        "use_cases": [
            "Enabling low-latency node-to-node network traffic",
            "Spreading instances across distinct hardware racks",
            "Isolating critical compute nodes physically"
        ],
        "related_services": [
            "EC2",
            "VPC",
            "HPC Clusters"
        ]
    },
    {
        "id": 29,
        "name": "Mainframe Modernization Compute",
        "full_name": "AWS Mainframe Modernization Compute",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS Mainframe Modernization Compute runs migrated legacy mainframe applications in AWS.",
        "use_cases": [
            "Hosting refactored COBOL applications",
            "Replatforming legacy relational databases",
            "Running automated mainframe regression tests"
        ],
        "related_services": [
            "App Runner",
            "ECS",
            "RDS"
        ]
    },
    {
        "id": 30,
        "name": "Trainium Compute",
        "full_name": "AWS Trainium Instances",
        "category": "Compute",
        "difficulty": "advanced",
        "description": "AWS Trainium compute instances accelerate deep learning model training at lower costs.",
        "use_cases": [
            "Training massive generative AI models",
            "Running neural network pre-training jobs",
            "Optimizing deep learning pipeline budgets"
        ],
        "related_services": [
            "EC2",
            "SageMaker",
            "EKS"
        ]
    },
    {
        "id": 31,
        "name": "S3",
        "full_name": "Amazon Simple Storage Service",
        "category": "Storage",
        "difficulty": "beginner",
        "description": "Amazon Simple Storage Service is an object storage service offering industry-leading scalability.",
        "use_cases": [
            "Hosting static website assets",
            "Storing backups and disaster recovery data",
            "Building central data lakes"
        ],
        "related_services": [
            "CloudFront",
            "IAM",
            "Athena"
        ]
    },
    {
        "id": 32,
        "name": "EBS",
        "full_name": "Amazon Elastic Block Store",
        "category": "Storage",
        "difficulty": "beginner",
        "description": "Amazon Elastic Block Store provides high-performance block storage volumes for EC2.",
        "use_cases": [
            "Hosting primary file systems on servers",
            "Storing database engine data files",
            "Running persistent operating systems"
        ],
        "related_services": [
            "EC2",
            "KMS",
            "Backup"
        ]
    },
    {
        "id": 33,
        "name": "EFS",
        "full_name": "Amazon Elastic File System",
        "category": "Storage",
        "difficulty": "intermediate",
        "description": "Amazon Elastic File System provides simple, serverless, elastic file storage.",
        "use_cases": [
            "Sharing configurations across server fleets",
            "Hosting media management assets locally",
            "Providing persistent volumes for containers"
        ],
        "related_services": [
            "EC2",
            "ECS",
            "Fargate"
        ]
    },
    {
        "id": 34,
        "name": "FSx for Windows",
        "full_name": "Amazon FSx for Windows File Server",
        "category": "Storage",
        "difficulty": "intermediate",
        "description": "Amazon FSx for Windows File Server offers fully managed Microsoft Windows file systems.",
        "use_cases": [
            "Hosting Windows-based home directories",
            "Sharing enterprise database files",
            "Supporting Microsoft IIS web servers"
        ],
        "related_services": [
            "Directory Service",
            "VPC",
            "Backup"
        ]
    },
    {
        "id": 35,
        "name": "FSx for Lustre",
        "full_name": "Amazon FSx for Lustre",
        "category": "Storage",
        "difficulty": "advanced",
        "description": "Amazon FSx for Lustre provides a high-performance file system optimized for fast workloads.",
        "use_cases": [
            "Feeding datasets to training models",
            "Processing high-performance computing files",
            "Analyzing seismic data formats"
        ],
        "related_services": [
            "S3",
            "ParallelCluster",
            "SageMaker"
        ]
    },
    {
        "id": 36,
        "name": "FSx for NetApp ONTAP",
        "full_name": "Amazon FSx for NetApp ONTAP",
        "category": "Storage",
        "difficulty": "advanced",
        "description": "Amazon FSx for NetApp ONTAP provides fully managed shared storage built on NetApp file systems.",
        "use_cases": [
            "Migrating on-premises NetApp shares",
            "Running enterprise enterprise block storage",
            "Managing file level snapshots"
        ],
        "related_services": [
            "VPC",
            "Transit Gateway",
            "Directory Service"
        ]
    },
    {
        "id": 37,
        "name": "FSx for OpenZFS",
        "full_name": "Amazon FSx for OpenZFS",
        "category": "Storage",
        "difficulty": "advanced",
        "description": "Amazon FSx for OpenZFS provides fully managed file storage built on the OpenZFS engine.",
        "use_cases": [
            "Hosting high-throughput media files",
            "Running database applications locally",
            "Accelerating dev-test iteration speeds"
        ],
        "related_services": [
            "VPC",
            "KMS",
            "Backup"
        ]
    },
    {
        "id": 38,
        "name": "S3 Glacier Flexible Retrieval",
        "full_name": "Amazon S3 Glacier Flexible Retrieval",
        "category": "Storage",
        "difficulty": "beginner",
        "description": "Amazon S3 Glacier Flexible Retrieval provides low-cost archive storage with retrieval in minutes.",
        "use_cases": [
            "Archiving corporate compliance records",
            "Retaining digital media source files",
            "Storing backup records for years"
        ],
        "related_services": [
            "S3",
            "Lifecycle Policies",
            "Backup"
        ]
    },
    {
        "id": 39,
        "name": "S3 Glacier Deep Archive",
        "full_name": "Amazon S3 Glacier Deep Archive",
        "category": "Storage",
        "difficulty": "beginner",
        "description": "Amazon S3 Glacier Deep Archive is AWS's lowest-cost storage class for long-term data retention.",
        "use_cases": [
            "Retaining clinical healthcare histories",
            "Storing mandatory financial audits",
            "Archiving legacy system backup files"
        ],
        "related_services": [
            "S3",
            "Lifecycle Policies",
            "Backup"
        ]
    },
    {
        "id": 40,
        "name": "Storage Gateway",
        "full_name": "AWS Storage Gateway",
        "category": "Storage",
        "difficulty": "intermediate",
        "description": "AWS Storage Gateway connects on-premises environments to cloud storage services.",
        "use_cases": [
            "Backing up local servers to S3",
            "Creating local file shares from cloud storage",
            "Implementing hybrid backup schedules"
        ],
        "related_services": [
            "S3",
            "EBS",
            "Direct Connect"
        ]
    },
    {
        "id": 41,
        "name": "AWS Backup",
        "full_name": "AWS Backup",
        "category": "Storage",
        "difficulty": "beginner",
        "description": "AWS Backup offers a fully managed service to centralize and automate data protection.",
        "use_cases": [
            "Scheduling daily database snapshots",
            "Automating EBS volume backup tasks",
            "Enforcing global compliance policies"
        ],
        "related_services": [
            "EBS",
            "RDS",
            "S3"
        ]
    },
    {
        "id": 42,
        "name": "DataSync",
        "full_name": "AWS DataSync",
        "category": "Storage",
        "difficulty": "intermediate",
        "description": "AWS DataSync simplifies and accelerates moving active data between on-premises and AWS.",
        "use_cases": [
            "Migrating file systems to S3 or EFS",
            "Replicating data for disaster recovery",
            "Syncing active files to the cloud"
        ],
        "related_services": [
            "S3",
            "EFS",
            "Direct Connect"
        ]
    },
    {
        "id": 43,
        "name": "Transfer Family",
        "full_name": "AWS Transfer Family",
        "category": "Storage",
        "difficulty": "intermediate",
        "description": "AWS Transfer Family manages fully SFTP, FTPS, and FTP transfers directly into S3 or EFS.",
        "use_cases": [
            "Receiving vendor files via SFTP",
            "Providing secure access to storage folders",
            "Automating data ingestion workflows"
        ],
        "related_services": [
            "S3",
            "EFS",
            "VPC"
        ]
    },
    {
        "id": 44,
        "name": "Snowball",
        "full_name": "AWS Snowball",
        "category": "Storage",
        "difficulty": "intermediate",
        "description": "AWS Snowball is a rugged, secure device used for physical data migration.",
        "use_cases": [
            "Migrating terabytes of local database files",
            "Transporting data from offline locations",
            "Collecting large field-study data files"
        ],
        "related_services": [
            "S3",
            "KMS",
            "IAM"
        ]
    },
    {
        "id": 45,
        "name": "Snowball Edge",
        "full_name": "AWS Snowball Edge",
        "category": "Storage",
        "difficulty": "advanced",
        "description": "AWS Snowball Edge provides local storage and compute capabilities in disconnected environments.",
        "use_cases": [
            "Running compute workloads on ships",
            "Analyzing sensor data in remote mines",
            "Migrating massive local file archives"
        ],
        "related_services": [
            "S3",
            "EC2",
            "IAM"
        ]
    },
    {
        "id": 46,
        "name": "Snowcone",
        "full_name": "AWS Snowcone",
        "category": "Storage",
        "difficulty": "intermediate",
        "description": "AWS Snowcone is a portable, ultra-rugged device for edge computing and data transfer.",
        "use_cases": [
            "Collecting drone footage in real-time",
            "Transferring edge sensor records physically",
            "Running small compute scripts remotely"
        ],
        "related_services": [
            "S3",
            "EC2",
            "DataSync"
        ]
    },
    {
        "id": 47,
        "name": "Snowmobile",
        "full_name": "AWS Snowmobile",
        "category": "Storage",
        "difficulty": "advanced",
        "description": "AWS Snowmobile is an exabyte-scale data transfer service using a shipping container.",
        "use_cases": [
            "Migrating entire database datacenters",
            "Transporting government archives to the cloud",
            "Moving massive media libraries"
        ],
        "related_services": [
            "S3",
            "Direct Connect",
            "VPC"
        ]
    },
    {
        "id": 48,
        "name": "S3 Intelligent-Tiering",
        "full_name": "Amazon S3 Intelligent-Tiering",
        "category": "Storage",
        "difficulty": "beginner",
        "description": "Amazon S3 Intelligent-Tiering optimizes costs by automatically moving data between access tiers.",
        "use_cases": [
            "Storing data with unpredictable access patterns",
            "Reducing costs without performance impact",
            "Automating object storage optimization"
        ],
        "related_services": [
            "S3",
            "Lifecycle Policies",
            "Athena"
        ]
    },
    {
        "id": 49,
        "name": "S3 Object Lambda",
        "full_name": "Amazon S3 Object Lambda",
        "category": "Storage",
        "difficulty": "advanced",
        "description": "Amazon S3 Object Lambda allows you to add custom code to S3 GET requests.",
        "use_cases": [
            "Redacting sensitive personal data on download",
            "Watermarking downloaded images dynamically",
            "Converting file formats on the fly"
        ],
        "related_services": [
            "S3",
            "Lambda",
            "IAM"
        ]
    },
    {
        "id": 50,
        "name": "S3 Access Points",
        "full_name": "Amazon S3 Access Points",
        "category": "Storage",
        "difficulty": "intermediate",
        "description": "Amazon S3 Access Points simplify managing data access for shared datasets.",
        "use_cases": [
            "Providing distinct permissions to team folders",
            "Restricting storage access to specific VPCs",
            "Simplifying bucket policy layouts"
        ],
        "related_services": [
            "S3",
            "VPC",
            "IAM"
        ]
    },
    {
        "id": 51,
        "name": "S3 Multi-Region Access Points",
        "full_name": "Amazon S3 Multi-Region Access Points",
        "category": "Storage",
        "difficulty": "advanced",
        "description": "Amazon S3 Multi-Region Access Points improve application performance across multiple regions.",
        "use_cases": [
            "Routing requests to the closest S3 bucket",
            "Building active-active multi-region apps",
            "Improving global data upload speeds"
        ],
        "related_services": [
            "S3",
            "Global Accelerator",
            "Route 53"
        ]
    },
    {
        "id": 52,
        "name": "S3 Storage Lens",
        "full_name": "Amazon S3 Storage Lens",
        "category": "Storage",
        "difficulty": "intermediate",
        "description": "Amazon S3 Storage Lens provides organization-wide visibility into object storage usage.",
        "use_cases": [
            "Auditing storage cost savings opportunities",
            "Tracking security configuration anomalies",
            "Visualizing growth across storage classes"
        ],
        "related_services": [
            "S3",
            "Organizations",
            "CloudWatch"
        ]
    },
    {
        "id": 53,
        "name": "EBS Snapshots",
        "full_name": "Amazon EBS Snapshots",
        "category": "Storage",
        "difficulty": "beginner",
        "description": "Amazon EBS Snapshots provide point-in-time backups of Elastic Block Store volumes.",
        "use_cases": [
            "Creating baseline server image backups",
            "Sharing volume states across regions",
            "Recovering deleted application files"
        ],
        "related_services": [
            "EBS",
            "EC2",
            "KMS"
        ]
    },
    {
        "id": 54,
        "name": "S3 Lifecycle Policies",
        "full_name": "Amazon S3 Lifecycle Policies",
        "category": "Storage",
        "difficulty": "beginner",
        "description": "Amazon S3 Lifecycle Policies automate the transition and deletion of S3 objects.",
        "use_cases": [
            "Moving logs to Glacier after 30 days",
            "Deleting temporary files automatically",
            "Optimizing S3 storage spend"
        ],
        "related_services": [
            "S3",
            "Glacier Flexible Retrieval",
            "Backup"
        ]
    },
    {
        "id": 55,
        "name": "S3 Replication",
        "full_name": "Amazon S3 Replication",
        "category": "Storage",
        "difficulty": "intermediate",
        "description": "Amazon S3 Replication automatically copies objects across Amazon S3 buckets.",
        "use_cases": [
            "Replicating data to a backup AWS account",
            "Improving latency by copying files globally",
            "Meeting legal data redundancy targets"
        ],
        "related_services": [
            "S3",
            "KMS",
            "IAM"
        ]
    },
    {
        "id": 56,
        "name": "RDS",
        "full_name": "Amazon Relational Database Service",
        "category": "Database",
        "difficulty": "beginner",
        "description": "Amazon Relational Database Service makes it easy to set up and scale relational databases.",
        "use_cases": [
            "Hosting web application databases",
            "Running customer transaction systems",
            "Migrating local PostgreSQL instances"
        ],
        "related_services": [
            "EC2",
            "EBS",
            "KMS"
        ]
    },
    {
        "id": 57,
        "name": "DynamoDB",
        "full_name": "Amazon DynamoDB",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon DynamoDB is a fully managed NoSQL database service providing single-digit millisecond latency.",
        "use_cases": [
            "Storing user session records",
            "Handling shopping cart states",
            "Tracking IoT sensor data streams"
        ],
        "related_services": [
            "Lambda",
            "API Gateway",
            "DAX"
        ]
    },
    {
        "id": 58,
        "name": "Aurora",
        "full_name": "Amazon Aurora",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon Aurora is a MySQL and PostgreSQL-compatible relational database built for the cloud.",
        "use_cases": [
            "Powering high-traffic SaaS backends",
            "Consolidating multiple database databases",
            "Running enterprise enterprise workloads"
        ],
        "related_services": [
            "RDS",
            "RDS Proxy",
            "KMS"
        ]
    },
    {
        "id": 59,
        "name": "Aurora Serverless",
        "full_name": "Amazon Aurora Serverless",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon Aurora Serverless is an on-demand auto-scaling configuration for Amazon Aurora.",
        "use_cases": [
            "Running databases for dev environments",
            "Powering applications with variable traffic",
            "Reducing database costs during idle time"
        ],
        "related_services": [
            "Aurora",
            "Lambda",
            "App Sync"
        ]
    },
    {
        "id": 60,
        "name": "ElastiCache",
        "full_name": "Amazon ElastiCache",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon ElastiCache makes it easy to deploy and scale popular open-source in-memory caches.",
        "use_cases": [
            "Caching heavy database queries",
            "Storing distributed web sessions",
            "Building real-time leaderboard applications"
        ],
        "related_services": [
            "RDS",
            "EC2",
            "DynamoDB"
        ]
    },
    {
        "id": 61,
        "name": "Redshift",
        "full_name": "Amazon Redshift",
        "category": "Database",
        "difficulty": "advanced",
        "description": "Amazon Redshift uses SQL to analyze structured and semi-structured data across data warehouses.",
        "use_cases": [
            "Aggregating business intelligence dashboards",
            "Analyzing terabytes of historical sales",
            "Running complex analytical reports"
        ],
        "related_services": [
            "S3",
            "Athena",
            "QuickSight"
        ]
    },
    {
        "id": 62,
        "name": "Neptune",
        "full_name": "Amazon Neptune",
        "category": "Database",
        "difficulty": "advanced",
        "description": "Amazon Neptune is a fast, reliable, fully managed graph database service.",
        "use_cases": [
            "Building social network applications",
            "Creating real-time fraud detection graphs",
            "Managing product recommendation engines"
        ],
        "related_services": [
            "VPC",
            "IAM",
            "SageMaker"
        ]
    },
    {
        "id": 63,
        "name": "QLDB",
        "full_name": "Amazon Quantum Ledger Database",
        "category": "Database",
        "difficulty": "advanced",
        "description": "Amazon Quantum Ledger Database provides a transparent, immutable, cryptographically verifiable transaction log.",
        "use_cases": [
            "Tracking manufacturing supply chains",
            "Recording financial transactions securely",
            "Maintaining history of vehicle registrations"
        ],
        "related_services": [
            "KMS",
            "IAM",
            "CloudTrail"
        ]
    },
    {
        "id": 64,
        "name": "Timestream",
        "full_name": "Amazon Timestream",
        "category": "Database",
        "difficulty": "advanced",
        "description": "Amazon Timestream is a fast, scalable, and serverless time series database service.",
        "use_cases": [
            "Tracking application performance logs",
            "Analyzing IoT device telemetry",
            "Monitoring network bandwidth changes"
        ],
        "related_services": [
            "IoT Core",
            "Kinesis",
            "QuickSight"
        ]
    },
    {
        "id": 65,
        "name": "DocumentDB",
        "full_name": "Amazon DocumentDB",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon DocumentDB is a fast, scalable, highly durable, and fully managed MongoDB-compatible database.",
        "use_cases": [
            "Storing content management databases",
            "Managing user profiles and catalog systems",
            "Migrating local MongoDB workloads"
        ],
        "related_services": [
            "EC2",
            "VPC",
            "Secrets Manager"
        ]
    },
    {
        "id": 66,
        "name": "Keyspaces",
        "full_name": "Amazon Keyspaces",
        "category": "Database",
        "difficulty": "advanced",
        "description": "Amazon Keyspaces is a scalable, highly available, and managed Apache Cassandra-compatible database.",
        "use_cases": [
            "Running high-throughput log databases",
            "Migrating Cassandra storage to serverless",
            "Storing large scale messaging records"
        ],
        "related_services": [
            "VPC",
            "IAM",
            "CloudWatch"
        ]
    },
    {
        "id": 67,
        "name": "MemoryDB for Redis",
        "full_name": "Amazon MemoryDB for Redis",
        "category": "Database",
        "difficulty": "advanced",
        "description": "Amazon MemoryDB for Redis is a Redis-compatible, durable, in-memory database service.",
        "use_cases": [
            "Building high-speed transactional APIs",
            "Powering real-time customer profiles",
            "Managing microsecond latency applications"
        ],
        "related_services": [
            "VPC",
            "IAM",
            "KMS"
        ]
    },
    {
        "id": 68,
        "name": "RDS Proxy",
        "full_name": "Amazon RDS Proxy",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon RDS Proxy is a highly available database proxy that pools database connections.",
        "use_cases": [
            "Preventing database connection exhaustion from Lambda",
            "Improving failover times for applications",
            "Enhancing security with secret credentials"
        ],
        "related_services": [
            "RDS",
            "Lambda",
            "Secrets Manager"
        ]
    },
    {
        "id": 69,
        "name": "DAX",
        "full_name": "Amazon DynamoDB Accelerator",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon DynamoDB Accelerator is a fully managed, highly available, in-memory cache for DynamoDB.",
        "use_cases": [
            "Reducing read response times to microseconds",
            "Caching high-volume gaming leaderboards",
            "Optimizing heavy database query patterns"
        ],
        "related_services": [
            "DynamoDB",
            "EC2",
            "VPC"
        ]
    },
    {
        "id": 70,
        "name": "Database Migration Service",
        "full_name": "AWS Database Migration Service",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "AWS Database Migration Service helps migrate databases to AWS quickly and securely.",
        "use_cases": [
            "Migrating local MySQL databases to RDS",
            "Replicating production databases live to the cloud",
            "Consolidating database engines to PostgreSQL"
        ],
        "related_services": [
            "RDS",
            "SCT",
            "VPC"
        ]
    },
    {
        "id": 71,
        "name": "Schema Conversion Tool",
        "full_name": "AWS Schema Conversion Tool",
        "category": "Database",
        "difficulty": "advanced",
        "description": "AWS Schema Conversion Tool makes database migrations predictable by converting schema formats.",
        "use_cases": [
            "Converting Oracle schemas to MySQL formats",
            "Analyzing application sql compatibility",
            "Generating migration assessment documents"
        ],
        "related_services": [
            "DMS",
            "RDS",
            "Redshift"
        ]
    },
    {
        "id": 72,
        "name": "Aurora Global Database",
        "full_name": "Amazon Aurora Global Database",
        "category": "Database",
        "difficulty": "advanced",
        "description": "Amazon Aurora Global Database enables fast local reads and disaster recovery globally.",
        "use_cases": [
            "Executing global multi-region reads",
            "Ensuring database disaster recovery plans",
            "Replicating data with sub-second latency"
        ],
        "related_services": [
            "Aurora",
            "Route 53",
            "KMS"
        ]
    },
    {
        "id": 73,
        "name": "RDS Multi-AZ",
        "full_name": "Amazon RDS Multi-AZ",
        "category": "Database",
        "difficulty": "beginner",
        "description": "Amazon RDS Multi-AZ provides enhanced availability and durability for database instances.",
        "use_cases": [
            "Enabling automated database failover",
            "Running database engine maintenance safely",
            "Ensuring continuous application uptime"
        ],
        "related_services": [
            "RDS",
            "VPC",
            "Route 53"
        ]
    },
    {
        "id": 74,
        "name": "Redshift Serverless",
        "full_name": "Amazon Redshift Serverless",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon Redshift Serverless makes it easy to run analytics without managing infrastructure.",
        "use_cases": [
            "Running ad-hoc analytical queries",
            "Developing and testing data warehouses",
            "Scaling analysis workloads automatically"
        ],
        "related_services": [
            "Redshift",
            "Athena",
            "S3"
        ]
    },
    {
        "id": 75,
        "name": "Redshift Spectrum",
        "full_name": "Amazon Redshift Spectrum",
        "category": "Database",
        "difficulty": "advanced",
        "description": "Amazon Redshift Spectrum lets you query unstructured data in S3 directly using SQL.",
        "use_cases": [
            "Combining warehouse data with S3 data",
            "Querying huge archived CSV folders",
            "Running complex analytics on S3 logs"
        ],
        "related_services": [
            "Redshift",
            "S3",
            "Glue"
        ]
    },
    {
        "id": 76,
        "name": "ElastiCache for Memcached",
        "full_name": "Amazon ElastiCache for Memcached",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon ElastiCache for Memcached is a managed Memcached-compatible in-memory service.",
        "use_cases": [
            "Caching simple key-value web states",
            "Reducing load on database backends",
            "Scaling horizontal caching pools"
        ],
        "related_services": [
            "EC2",
            "RDS",
            "VPC"
        ]
    },
    {
        "id": 77,
        "name": "ElastiCache for Redis",
        "full_name": "Amazon ElastiCache for Redis",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon ElastiCache for Redis is a managed Redis-compatible in-memory caching service.",
        "use_cases": [
            "Caching nested application records",
            "Powering publisher message queues",
            "Managing geospatial data arrays"
        ],
        "related_services": [
            "EC2",
            "RDS",
            "VPC"
        ]
    },
    {
        "id": 78,
        "name": "Neptune Serverless",
        "full_name": "Amazon Neptune Serverless",
        "category": "Database",
        "difficulty": "advanced",
        "description": "Amazon Neptune Serverless automatically scales graph database workloads.",
        "use_cases": [
            "Running variable graph analytics jobs",
            "Handling unpredictable fraud detection spikes",
            "Optimizing Neptune hosting budgets"
        ],
        "related_services": [
            "Neptune",
            "Lambda",
            "VPC"
        ]
    },
    {
        "id": 79,
        "name": "DynamoDB Streams",
        "full_name": "Amazon DynamoDB Streams",
        "category": "Database",
        "difficulty": "intermediate",
        "description": "Amazon DynamoDB Streams captures time-ordered sequences of item-level modifications.",
        "use_cases": [
            "Triggering notifications on database edits",
            "Syncing database changes with search indexes",
            "Replicating data tables custom formats"
        ],
        "related_services": [
            "DynamoDB",
            "Lambda",
            "SNS"
        ]
    },
    {
        "id": 80,
        "name": "RDS Custom",
        "full_name": "Amazon RDS Custom",
        "category": "Database",
        "difficulty": "advanced",
        "description": "Amazon RDS Custom provides database automation while maintaining operating system access.",
        "use_cases": [
            "Running custom database engine plugins",
            "Accessing underlying operating system settings",
            "Hosting legacy applications requiring DB patches"
        ],
        "related_services": [
            "RDS",
            "EC2",
            "KMS"
        ]
    },
    {
        "id": 81,
        "name": "VPC",
        "full_name": "Amazon Virtual Private Cloud",
        "category": "Networking",
        "difficulty": "beginner",
        "description": "Amazon Virtual Private Cloud lets you provision a logically isolated section of the AWS Cloud.",
        "use_cases": [
            "Isolating application server fleets",
            "Configuring custom IP ranges and subnets",
            "Securing databases from public access"
        ],
        "related_services": [
            "EC2",
            "IAM",
            "Route 53"
        ]
    },
    {
        "id": 82,
        "name": "CloudFront",
        "full_name": "Amazon CloudFront",
        "category": "Networking",
        "difficulty": "beginner",
        "description": "Amazon CloudFront is a fast content delivery network service that securely delivers data.",
        "use_cases": [
            "Caching static assets globally",
            "Streaming high-definition video files",
            "Enabling SSL termination at edge locations"
        ],
        "related_services": [
            "S3",
            "ACM",
            "WAF"
        ]
    },
    {
        "id": 83,
        "name": "Route 53",
        "full_name": "Amazon Route 53",
        "category": "Networking",
        "difficulty": "beginner",
        "description": "Amazon Route 53 is a highly available and scalable cloud Domain Name System service.",
        "use_cases": [
            "Registering custom domain names",
            "Routing web traffic to load balancers",
            "Configuring health checks for failovers"
        ],
        "related_services": [
            "EC2",
            "ELB",
            "CloudFront"
        ]
    },
    {
        "id": 84,
        "name": "API Gateway",
        "full_name": "Amazon API Gateway",
        "category": "Networking",
        "difficulty": "intermediate",
        "description": "Amazon API Gateway is a fully managed service that makes it easy to publish APIs.",
        "use_cases": [
            "Exposing serverless backends to client apps",
            "Throttling API request volumes",
            "Authenticating backend API requests"
        ],
        "related_services": [
            "Lambda",
            "Cognito",
            "WAF"
        ]
    },
    {
        "id": 85,
        "name": "Direct Connect",
        "full_name": "AWS Direct Connect",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "AWS Direct Connect establishes a dedicated network connection from your premises to AWS.",
        "use_cases": [
            "Bypassing internet routes for data transfers",
            "Creating secure private network tunnels",
            "Reducing hybrid networking bandwidth costs"
        ],
        "related_services": [
            "VPC",
            "Transit Gateway",
            "Route 53"
        ]
    },
    {
        "id": 86,
        "name": "Transit Gateway",
        "full_name": "AWS Transit Gateway",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "AWS Transit Gateway connects Amazon VPCs and on-premises networks through a central hub.",
        "use_cases": [
            "Simplifying network architecture across accounts",
            "Routing traffic between multiple VPCs",
            "Enforcing global network access rules"
        ],
        "related_services": [
            "VPC",
            "Direct Connect",
            "Route 53"
        ]
    },
    {
        "id": 87,
        "name": "Global Accelerator",
        "full_name": "AWS Global Accelerator",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "AWS Global Accelerator improves user traffic performance using AWS's global network.",
        "use_cases": [
            "Providing static IP addresses globally",
            "Failing over traffic between regions in seconds",
            "Improving latency for international clients"
        ],
        "related_services": [
            "ELB",
            "EC2",
            "Route 53"
        ]
    },
    {
        "id": 88,
        "name": "App Mesh",
        "full_name": "AWS App Mesh",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "AWS App Mesh provides application-level networking for microservices.",
        "use_cases": [
            "Standardizing communications between services",
            "Configuring service-to-service traffic routing",
            "Monitoring microservice network performance"
        ],
        "related_services": [
            "ECS",
            "EKS",
            "Cloud Map"
        ]
    },
    {
        "id": 89,
        "name": "Cloud Map",
        "full_name": "AWS Cloud Map",
        "category": "Networking",
        "difficulty": "intermediate",
        "description": "AWS Cloud Map is a cloud resource discovery service for microservices.",
        "use_cases": [
            "Registering dynamic container IPs",
            "Simplifying microservice discovery rules",
            "Accessing services using custom names"
        ],
        "related_services": [
            "ECS",
            "EKS",
            "App Mesh"
        ]
    },
    {
        "id": 90,
        "name": "Network Firewall",
        "full_name": "AWS Network Firewall",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "AWS Network Firewall protects your VPCs with network traffic filtering rules.",
        "use_cases": [
            "Filtering outbound web domain requests",
            "Inspecting traffic with stateful rule layers",
            "Preventing unauthorized network intrusions"
        ],
        "related_services": [
            "VPC",
            "Route 53",
            "CloudWatch"
        ]
    },
    {
        "id": 91,
        "name": "PrivateLink",
        "full_name": "AWS PrivateLink",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "AWS PrivateLink provides private connectivity between VPCs and AWS services.",
        "use_cases": [
            "Connecting to services without public IPs",
            "Sharing internal SaaS tools securely",
            "Routing traffic over AWS backbone"
        ],
        "related_services": [
            "VPC",
            "VPC Endpoints",
            "IAM"
        ]
    },
    {
        "id": 92,
        "name": "VPC Peering",
        "full_name": "AWS VPC Peering",
        "category": "Networking",
        "difficulty": "intermediate",
        "description": "AWS VPC Peering allows you to route traffic between VPCs using private IP addresses.",
        "use_cases": [
            "Connecting two development environment VPCs",
            "Sharing file databases between different systems",
            "Routing traffic securely across accounts"
        ],
        "related_services": [
            "VPC",
            "Route 53",
            "IAM"
        ]
    },
    {
        "id": 93,
        "name": "VPC Endpoints",
        "full_name": "AWS VPC Endpoints",
        "category": "Networking",
        "difficulty": "intermediate",
        "description": "AWS VPC Endpoints connect your VPC privately to supported AWS services.",
        "use_cases": [
            "Downloading S3 files without public gateways",
            "Publishing SNS messages from private subnets",
            "Accessing DynamoDB via private endpoints"
        ],
        "related_services": [
            "VPC",
            "PrivateLink",
            "S3"
        ]
    },
    {
        "id": 94,
        "name": "ELB",
        "full_name": "Elastic Load Balancing",
        "category": "Networking",
        "difficulty": "beginner",
        "description": "Elastic Load Balancing automatically distributes incoming traffic across multiple targets.",
        "use_cases": [
            "Balancing traffic across web servers",
            "Failing over traffic to healthy nodes",
            "Handling high-volume network traffic"
        ],
        "related_services": [
            "EC2",
            "VPC",
            "Route 53"
        ]
    },
    {
        "id": 95,
        "name": "ALB",
        "full_name": "Application Load Balancer",
        "category": "Networking",
        "difficulty": "beginner",
        "description": "Application Load Balancer routes traffic based on application-level content.",
        "use_cases": [
            "Routing requests based on URL paths",
            "Hosting multiple domains on one load balancer",
            "Enabling HTTPS container routing"
        ],
        "related_services": [
            "EC2",
            "ECS",
            "ACM"
        ]
    },
    {
        "id": 96,
        "name": "NLB",
        "full_name": "Network Load Balancer",
        "category": "Networking",
        "difficulty": "intermediate",
        "description": "Network Load Balancer scales to handle millions of requests per second with ultra-low latency.",
        "use_cases": [
            "Routing raw TCP and UDP connections",
            "Hosting high-throughput gaming backends",
            "Exposing static IP addresses for client apps"
        ],
        "related_services": [
            "EC2",
            "EKS",
            "VPC"
        ]
    },
    {
        "id": 97,
        "name": "GLB",
        "full_name": "Gateway Load Balancer",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "Gateway Load Balancer deploys and scales virtual network appliances.",
        "use_cases": [
            "Routing traffic through third-party firewalls",
            "Scaling network inspection appliances automatically",
            "Simplifying security device routing topologies"
        ],
        "related_services": [
            "VPC",
            "Network Firewall",
            "Route 53"
        ]
    },
    {
        "id": 98,
        "name": "Internet Gateway",
        "full_name": "AWS Internet Gateway",
        "category": "Networking",
        "difficulty": "beginner",
        "description": "AWS Internet Gateway allows communication between your VPC and the internet.",
        "use_cases": [
            "Enabling public access to web servers",
            "Providing internet routes for public subnets",
            "Binding public IP addresses to resources"
        ],
        "related_services": [
            "VPC",
            "EC2",
            "Route 53"
        ]
    },
    {
        "id": 99,
        "name": "NAT Gateway",
        "full_name": "AWS NAT Gateway",
        "category": "Networking",
        "difficulty": "beginner",
        "description": "AWS NAT Gateway enables instances in private subnets to connect to the internet.",
        "use_cases": [
            "Downloading package updates on private servers",
            "Calling third-party APIs from secure nodes",
            "Masking private server IP addresses"
        ],
        "related_services": [
            "VPC",
            "Internet Gateway",
            "Route 53"
        ]
    },
    {
        "id": 100,
        "name": "VPN Gateway",
        "full_name": "AWS Virtual Private Gateway",
        "category": "Networking",
        "difficulty": "intermediate",
        "description": "AWS Virtual Private Gateway connects your VPC to your on-premises network.",
        "use_cases": [
            "Establishing hybrid network tunnels",
            "Accessing private AWS environments from offices",
            "Routing office traffic to cloud VPCs"
        ],
        "related_services": [
            "VPC",
            "Site-to-Site VPN",
            "Direct Connect"
        ]
    },
    {
        "id": 101,
        "name": "Client VPN",
        "full_name": "AWS Client VPN",
        "category": "Networking",
        "difficulty": "intermediate",
        "description": "AWS Client VPN provides secure OpenVPN connections to AWS and on-premises resources.",
        "use_cases": [
            "Connecting remote employees to private VPCs",
            "Authenticating developer access to secure databases",
            "Managing remote user access policies"
        ],
        "related_services": [
            "VPC",
            "Directory Service",
            "ACM"
        ]
    },
    {
        "id": 102,
        "name": "Site-to-Site VPN",
        "full_name": "AWS Site-to-Site VPN",
        "category": "Networking",
        "difficulty": "intermediate",
        "description": "AWS Site-to-Site VPN creates secure IPSec tunnels between on-premises and AWS.",
        "use_cases": [
            "Connecting office networks to AWS VPCs",
            "Backing up local servers over VPN tunnels",
            "Enabling hybrid network communication"
        ],
        "related_services": [
            "VPC",
            "VPN Gateway",
            "Transit Gateway"
        ]
    },
    {
        "id": 103,
        "name": "Route 53 Resolver",
        "full_name": "Amazon Route 53 Resolver",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "Amazon Route 53 Resolver routes DNS queries between VPCs and your network.",
        "use_cases": [
            "Resolving local office domains from AWS",
            "Answering AWS domain queries from offices",
            "Managing hybrid DNS resolution pools"
        ],
        "related_services": [
            "Route 53",
            "VPC",
            "Direct Connect"
        ]
    },
    {
        "id": 104,
        "name": "Traffic Mirroring",
        "full_name": "VPC Traffic Mirroring",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "VPC Traffic Mirroring copies network traffic from EC2 interfaces for analysis.",
        "use_cases": [
            "Analyzing traffic for security threats",
            "Debugging deep network connectivity issues",
            "Feeding network traffic to inspection tools"
        ],
        "related_services": [
            "VPC",
            "EC2",
            "NLB"
        ]
    },
    {
        "id": 105,
        "name": "Reachability Analyzer",
        "full_name": "VPC Reachability Analyzer",
        "category": "Networking",
        "difficulty": "intermediate",
        "description": "VPC Reachability Analyzer tests network connectivity between resources in your VPCs.",
        "use_cases": [
            "Debugging blocked network traffic paths",
            "Verifying security group configurations",
            "Checking route table path viability"
        ],
        "related_services": [
            "VPC",
            "Security Group",
            "Network Access Analyzer"
        ]
    },
    {
        "id": 106,
        "name": "Route 53 Profiles",
        "full_name": "Amazon Route 53 Profiles",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "Amazon Route 53 Profiles share DNS settings across multiple VPCs in an organization.",
        "use_cases": [
            "Standardizing private DNS rules across accounts",
            "Enforcing uniform resolver rule groups",
            "Simplifying organizational DNS management"
        ],
        "related_services": [
            "Route 53",
            "Organizations",
            "VPC"
        ]
    },
    {
        "id": 107,
        "name": "Network Manager",
        "full_name": "AWS Network Manager",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "AWS Network Manager provides a central dashboard to monitor global network infrastructure.",
        "use_cases": [
            "Visualizing global transit gateway networks",
            "Monitoring connections to hybrid offices",
            "Tracking network latency and health metrics"
        ],
        "related_services": [
            "Transit Gateway",
            "Cloud WAN",
            "CloudWatch"
        ]
    },
    {
        "id": 108,
        "name": "Verified Access",
        "full_name": "AWS Verified Access",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "AWS Verified Access provides secure serverless access to corporate applications.",
        "use_cases": [
            "Implementing Zero Trust access for web apps",
            "Connecting employees without client VPN tools",
            "Validating access based on device health"
        ],
        "related_services": [
            "VPC",
            "IAM Identity Center",
            "WAF"
        ]
    },
    {
        "id": 109,
        "name": "Network Access Analyzer",
        "full_name": "AWS Network Access Analyzer",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "AWS Network Access Analyzer identifies unintended network access to your resources.",
        "use_cases": [
            "Verifying that databases are isolated",
            "Auditing internet path compliance guidelines",
            "Checking network security perimeter states"
        ],
        "related_services": [
            "VPC",
            "Security Hub",
            "Config"
        ]
    },
    {
        "id": 110,
        "name": "Cloud WAN",
        "full_name": "AWS Cloud WAN",
        "category": "Networking",
        "difficulty": "advanced",
        "description": "AWS Cloud WAN builds and operates global wide area networks across AWS.",
        "use_cases": [
            "Connecting global branches to cloud hubs",
            "Applying uniform network policies worldwide",
            "Simplifying global data transit paths"
        ],
        "related_services": [
            "VPC",
            "Transit Gateway",
            "Network Manager"
        ]
    },
    {
        "id": 111,
        "name": "IAM",
        "full_name": "AWS Identity and Access Management",
        "category": "Security",
        "difficulty": "beginner",
        "description": "AWS Identity and Access Management securely manages access to AWS services and resources.",
        "use_cases": [
            "Creating individual user login keys",
            "Restricting database access to API servers",
            "Enforcing multi-factor login checks"
        ],
        "related_services": [
            "KMS",
            "Organizations",
            "Config"
        ]
    },
    {
        "id": 112,
        "name": "KMS",
        "full_name": "AWS Key Management Service",
        "category": "Security",
        "difficulty": "beginner",
        "description": "AWS Key Management Service makes it easy to create and control cryptographic keys.",
        "use_cases": [
            "Encrypting S3 storage objects",
            "Managing database encryption passwords",
            "Signing application API data packets"
        ],
        "related_services": [
            "IAM",
            "CloudTrail",
            "S3"
        ]
    },
    {
        "id": 113,
        "name": "Secrets Manager",
        "full_name": "AWS Secrets Manager",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "AWS Secrets Manager helps protect secrets needed to access your applications.",
        "use_cases": [
            "Rotating database passwords automatically",
            "Storing API keys for external services",
            "Restricting secret access using IAM"
        ],
        "related_services": [
            "RDS",
            "IAM",
            "KMS"
        ]
    },
    {
        "id": 114,
        "name": "WAF",
        "full_name": "AWS Web Application Firewall",
        "category": "Security",
        "difficulty": "beginner",
        "description": "AWS Web Application Firewall protects web applications from common web exploits.",
        "use_cases": [
            "Blocking SQL injection attack attempts",
            "Restricting site access to specific countries",
            "Preventing automated scrapers from loading pages"
        ],
        "related_services": [
            "CloudFront",
            "ALB",
            "API Gateway"
        ]
    },
    {
        "id": 115,
        "name": "Shield",
        "full_name": "AWS Shield",
        "category": "Security",
        "difficulty": "beginner",
        "description": "AWS Shield is a managed Distributed Denial of Service protection service.",
        "use_cases": [
            "Protecting domain name servers from attacks",
            "Defending web portals from volumetric spikes",
            "Ensuring constant uptime for public routes"
        ],
        "related_services": [
            "Route 53",
            "CloudFront",
            "ELB"
        ]
    },
    {
        "id": 116,
        "name": "Shield Advanced",
        "full_name": "AWS Shield Advanced",
        "category": "Security",
        "difficulty": "advanced",
        "description": "AWS Shield Advanced provides expanded DDoS protection and access to response teams.",
        "use_cases": [
            "Securing enterprise web portals from attacks",
            "Obtaining financial protection for scaling costs",
            "Accessing specialized security response experts"
        ],
        "related_services": [
            "Shield",
            "Route 53",
            "WAF"
        ]
    },
    {
        "id": 117,
        "name": "GuardDuty",
        "full_name": "Amazon GuardDuty",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "Amazon GuardDuty is a threat detection service that continuously monitors for malicious activity.",
        "use_cases": [
            "Detecting compromised database server instances",
            "Monitoring network calls to known malware nodes",
            "Alerting on unauthorized credential usage patterns"
        ],
        "related_services": [
            "IAM",
            "CloudTrail",
            "Security Hub"
        ]
    },
    {
        "id": 118,
        "name": "Inspector",
        "full_name": "Amazon Inspector",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "Amazon Inspector automatedly scans workloads for software vulnerabilities and network exposure.",
        "use_cases": [
            "Scanning container images for CVE bugs",
            "Checking EC2 nodes for open ports",
            "Generating software vulnerability audit logs"
        ],
        "related_services": [
            "EC2",
            "ECR",
            "Systems Manager"
        ]
    },
    {
        "id": 119,
        "name": "Macie",
        "full_name": "Amazon Macie",
        "category": "Security",
        "difficulty": "advanced",
        "description": "Amazon Macie is a fully managed data security service that uses machine learning.",
        "use_cases": [
            "Discovering public S3 buckets with PII",
            "Scanning file uploads for credit card numbers",
            "Auditing personal database records in S3"
        ],
        "related_services": [
            "S3",
            "IAM",
            "Security Hub"
        ]
    },
    {
        "id": 120,
        "name": "Security Hub",
        "full_name": "AWS Security Hub",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "AWS Security Hub provides a comprehensive view of your security state.",
        "use_cases": [
            "Aggregating security alerts from GuardDuty",
            "Auditing systems against industry benchmarks",
            "Filing centralized compliance reports automatically"
        ],
        "related_services": [
            "GuardDuty",
            "Inspector",
            "Macie"
        ]
    },
    {
        "id": 121,
        "name": "Detective",
        "full_name": "Amazon Detective",
        "category": "Security",
        "difficulty": "advanced",
        "description": "Amazon Detective makes it easy to analyze and investigate security findings.",
        "use_cases": [
            "Tracing root causes of suspicious API calls",
            "Visualizing connections during hacking incidents",
            "Investigating compromised server credentials"
        ],
        "related_services": [
            "GuardDuty",
            "Security Hub",
            "CloudTrail"
        ]
    },
    {
        "id": 122,
        "name": "Certificate Manager",
        "full_name": "AWS Certificate Manager",
        "category": "Security",
        "difficulty": "beginner",
        "description": "AWS Certificate Manager provisions and manages public and private SSL certificates.",
        "use_cases": [
            "Securing web connections with HTTPS",
            "Renewing domain certificates automatically",
            "Provisioning internal site encryption certs"
        ],
        "related_services": [
            "Route 53",
            "CloudFront",
            "ALB"
        ]
    },
    {
        "id": 123,
        "name": "Cognito",
        "full_name": "Amazon Cognito",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "Amazon Cognito adds user sign-up, sign-in, and access control to web apps.",
        "use_cases": [
            "Adding social login buttons to apps",
            "Managing user account registration processes",
            "Securing API gateways with user tokens"
        ],
        "related_services": [
            "API Gateway",
            "Lambda",
            "WAF"
        ]
    },
    {
        "id": 124,
        "name": "Cognito User Pools",
        "full_name": "Amazon Cognito User Pools",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "Amazon Cognito User Pools provide a secure directory that scales to millions of users.",
        "use_cases": [
            "Hosting standard user login forms",
            "Verifying customer email confirmation codes",
            "Storing user profile attributes securely"
        ],
        "related_services": [
            "Cognito",
            "Lambda",
            "SES"
        ]
    },
    {
        "id": 125,
        "name": "Cognito Identity Pools",
        "full_name": "Amazon Cognito Identity Pools",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "Amazon Cognito Identity Pools authorize users to access AWS resources directly.",
        "use_cases": [
            "Providing temp S3 credentials to users",
            "Allowing mobile apps to write to DynamoDB",
            "Exposing secure client upload tunnels"
        ],
        "related_services": [
            "Cognito",
            "S3",
            "IAM"
        ]
    },
    {
        "id": 126,
        "name": "IAM Identity Center",
        "full_name": "AWS IAM Identity Center",
        "category": "Security",
        "difficulty": "beginner",
        "description": "AWS IAM Identity Center centralizes single sign-on access to AWS accounts.",
        "use_cases": [
            "Logging into AWS consoles with GSuite",
            "Assigning developer permissions across organization units",
            "Managing team credentials from one hub"
        ],
        "related_services": [
            "IAM",
            "Organizations",
            "Directory Service"
        ]
    },
    {
        "id": 127,
        "name": "Resource Access Manager",
        "full_name": "AWS Resource Access Manager",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "AWS Resource Access Manager securely shares resources across AWS accounts.",
        "use_cases": [
            "Sharing private subnets with developer teams",
            "Accessing central database instances from subnets",
            "Simplifying multi-account transit gateways"
        ],
        "related_services": [
            "VPC",
            "Organizations",
            "Transit Gateway"
        ]
    },
    {
        "id": 128,
        "name": "Organizations SCPs",
        "full_name": "AWS Organizations Service Control Policies",
        "category": "Security",
        "difficulty": "advanced",
        "description": "AWS Organizations SCPs offer central control over maximum permissions for accounts.",
        "use_cases": [
            "Blocking root login use across organization",
            "Restricting allowed hosting regions centrally",
            "Enforcing strict security baseline settings"
        ],
        "related_services": [
            "Organizations",
            "IAM",
            "Config"
        ]
    },
    {
        "id": 129,
        "name": "CloudHSM",
        "full_name": "AWS CloudHSM",
        "category": "Security",
        "difficulty": "advanced",
        "description": "AWS CloudHSM provides hardware security modules for dedicated key storage.",
        "use_cases": [
            "Generating keys in dedicated physical devices",
            "Securing databases with custom database keys",
            "Meeting strict local financial certifications"
        ],
        "related_services": [
            "KMS",
            "VPC",
            "IAM"
        ]
    },
    {
        "id": 130,
        "name": "Artifact",
        "full_name": "AWS Artifact",
        "category": "Security",
        "difficulty": "beginner",
        "description": "AWS Artifact provides on-demand access to AWS's security compliance reports.",
        "use_cases": [
            "Downloading SOC audit documentation PDFs",
            "Reviewing ISO certification guidelines",
            "Signing legal business associate agreements"
        ],
        "related_services": [
            "Organizations",
            "IAM",
            "Audit Manager"
        ]
    },
    {
        "id": 131,
        "name": "Audit Manager",
        "full_name": "AWS Audit Manager",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "AWS Audit Manager continuously audits your AWS usage to simplify risk management.",
        "use_cases": [
            "Automating data collection for regulations",
            "Tracking changes to system resources",
            "Filing audit reports to review teams"
        ],
        "related_services": [
            "Config",
            "CloudTrail",
            "Artifact"
        ]
    },
    {
        "id": 132,
        "name": "Signer",
        "full_name": "AWS Signer",
        "category": "Security",
        "difficulty": "advanced",
        "description": "AWS Signer is a fully managed code signing service.",
        "use_cases": [
            "Verifying authenticity of Lambda packages",
            "Ensuring container source security parameters",
            "Signing script files before execution runs"
        ],
        "related_services": [
            "Lambda",
            "ECR",
            "IAM"
        ]
    },
    {
        "id": 133,
        "name": "Verified Permissions",
        "full_name": "Amazon Verified Permissions",
        "category": "Security",
        "difficulty": "advanced",
        "description": "Amazon Verified Permissions provides fine-grained authorization for custom applications.",
        "use_cases": [
            "Managing access rules for application APIs",
            "Separating authorization logic from codebase code",
            "Validating user actions at scale"
        ],
        "related_services": [
            "Cognito",
            "IAM Identity Center",
            "APIGateway"
        ]
    },
    {
        "id": 134,
        "name": "Security Lake",
        "full_name": "Amazon Security Lake",
        "category": "Security",
        "difficulty": "advanced",
        "description": "Amazon Security Lake automatically centralizes security data from cloud and local sources.",
        "use_cases": [
            "Aggregating VPC flow logs for analysis",
            "Analyzing security records in centralized folders",
            "Feeding log data to analytics dashboards"
        ],
        "related_services": [
            "S3",
            "GuardDuty",
            "OpenSearch"
        ]
    },
    {
        "id": 135,
        "name": "Directory Service",
        "full_name": "AWS Directory Service",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "AWS Directory Service enables your workloads to use Microsoft Active Directory.",
        "use_cases": [
            "Connecting AWS resources to corporate domains",
            "Managing windows user configurations in clouds",
            "Hosting domain controller replicas"
        ],
        "related_services": [
            "VPC",
            "IAM Identity Center",
            "FSx for Windows"
        ]
    },
    {
        "id": 136,
        "name": "IAM Access Analyzer",
        "full_name": "AWS IAM Access Analyzer",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "AWS IAM Access Analyzer helps identify resources shared with external entities.",
        "use_cases": [
            "Flagging public S3 bucket permissions",
            "Auditing external access to KMS keys",
            "Reviewing IAM roles with wide scopes"
        ],
        "related_services": [
            "IAM",
            "Security Hub",
            "Config"
        ]
    },
    {
        "id": 137,
        "name": "Systems Manager Session Manager (Security)",
        "full_name": "AWS Systems Manager Session Manager",
        "category": "Security",
        "difficulty": "beginner",
        "description": "AWS Systems Manager Session Manager provides secure instance management without bastion hosts.",
        "use_cases": [
            "Logging into shell shells securely",
            "Eliminating need for SSH ports open",
            "Auditing shell command history records"
        ],
        "related_services": [
            "Systems Manager",
            "IAM",
            "CloudTrail"
        ]
    },
    {
        "id": 138,
        "name": "GuardDuty Malware Protection",
        "full_name": "Amazon GuardDuty Malware Protection",
        "category": "Security",
        "difficulty": "intermediate",
        "description": "Amazon GuardDuty Malware Protection scans EBS volumes for malicious files.",
        "use_cases": [
            "Scanning server disks when alerts trigger",
            "Detecting ransomware files in database storage",
            "Cleaning file storage areas automatically"
        ],
        "related_services": [
            "GuardDuty",
            "EBS",
            "Security Hub"
        ]
    },
    {
        "id": 139,
        "name": "Verified Access (Security)",
        "full_name": "AWS Verified Access Security",
        "category": "Security",
        "difficulty": "advanced",
        "description": "AWS Verified Access Security routes application connections through strict policy checks.",
        "use_cases": [
            "Enforcing device trust checks on login",
            "Integrating security providers with endpoints",
            "Validating remote workforce network requests"
        ],
        "related_services": [
            "Verified Access",
            "IAM Identity Center",
            "WAF"
        ]
    },
    {
        "id": 140,
        "name": "Network Access Analyzer (Security)",
        "full_name": "AWS Network Access Analyzer Security",
        "category": "Security",
        "difficulty": "advanced",
        "description": "AWS Network Access Analyzer Security inspects and validates network path boundaries.",
        "use_cases": [
            "Checking internet entry paths periodically",
            "Auditing private server isolation guidelines",
            "Validating subnet firewall routing tables"
        ],
        "related_services": [
            "Network Access Analyzer",
            "VPC",
            "Config"
        ]
    },
    {
        "id": 141,
        "name": "SageMaker",
        "full_name": "Amazon SageMaker",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon SageMaker is a fully managed service that helps build, train, and deploy machine learning models.",
        "use_cases": [
            "Training custom computer vision systems",
            "Hosting deep learning REST models",
            "Cleaning datasets in cloud notebooks"
        ],
        "related_services": [
            "S3",
            "ECR",
            "IAM"
        ]
    },
    {
        "id": 142,
        "name": "Bedrock",
        "full_name": "Amazon Bedrock",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "Amazon Bedrock is a fully managed service that makes foundation models available via an API.",
        "use_cases": [
            "Generating marketing copy using AI",
            "Building interactive customer support agents",
            "Embedding text arrays for semantic searches"
        ],
        "related_services": [
            "Lambda",
            "S3",
            "IAM Identity Center"
        ]
    },
    {
        "id": 143,
        "name": "Rekognition",
        "full_name": "Amazon Rekognition",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "Amazon Rekognition makes it easy to add image and video analysis to your applications.",
        "use_cases": [
            "Detecting adult content in user uploads",
            "Verifying face matches on profiles",
            "Extracting text tags from street photos"
        ],
        "related_services": [
            "S3",
            "Lambda",
            "IAM"
        ]
    },
    {
        "id": 144,
        "name": "Comprehend",
        "full_name": "Amazon Comprehend",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "Amazon Comprehend uses natural language processing to find insights in text datasets.",
        "use_cases": [
            "Analyzing sentiment on product reviews",
            "Extracting patient records from doctors notes",
            "Detecting language flags in chats"
        ],
        "related_services": [
            "S3",
            "Translate",
            "Kinesis"
        ]
    },
    {
        "id": 145,
        "name": "Translate",
        "full_name": "Amazon Translate",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "Amazon Translate is a neural machine translation service that delivers fast translation.",
        "use_cases": [
            "Translating catalog descriptions to Spanish",
            "Enabling real-time chat translation",
            "Converting documentation files to local languages"
        ],
        "related_services": [
            "S3",
            "Comprehend",
            "Polly"
        ]
    },
    {
        "id": 146,
        "name": "Polly",
        "full_name": "Amazon Polly",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "Amazon Polly turns text into lifelike speech to build speech-enabled applications.",
        "use_cases": [
            "Generating audio file audiobooks",
            "Powering telephone voice reply engines",
            "Reading blog posts aloud to users"
        ],
        "related_services": [
            "S3",
            "Translate",
            "Lex"
        ]
    },
    {
        "id": 147,
        "name": "Lex",
        "full_name": "Amazon Lex",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon Lex is a service for building conversational interfaces using voice and text.",
        "use_cases": [
            "Building phone support voice response menus",
            "Creating facebook chat assistant profiles",
            "Automating appointment scheduling requests"
        ],
        "related_services": [
            "Lambda",
            "Polly",
            "Cognito"
        ]
    },
    {
        "id": 148,
        "name": "Textract",
        "full_name": "Amazon Textract",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "Amazon Textract automatically extracts text and data from scanned PDF documents.",
        "use_cases": [
            "Ingesting invoice forms into databases",
            "Reading medical charts into databases",
            "Converting bank statements to spreadsheets"
        ],
        "related_services": [
            "S3",
            "Lambda",
            "DynamoDB"
        ]
    },
    {
        "id": 149,
        "name": "Forecast",
        "full_name": "Amazon Forecast",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "Amazon Forecast uses machine learning to deliver highly accurate demand forecasts.",
        "use_cases": [
            "Predicting monthly inventory unit targets",
            "Planning workforce requirements for shifts",
            "Estimating computing bandwidth needs"
        ],
        "related_services": [
            "S3",
            "QuickSight",
            "Redshift"
        ]
    },
    {
        "id": 150,
        "name": "Personalize",
        "full_name": "Amazon Personalize",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "Amazon Personalize creates real-time personalization and recommendation features.",
        "use_cases": [
            "Displaying tailored products to shoppers",
            "Curating media feeds for subscribers",
            "Suggesting next steps in education paths"
        ],
        "related_services": [
            "S3",
            "Kinesis",
            "DynamoDB"
        ]
    },
    {
        "id": 151,
        "name": "Fraud Detector",
        "full_name": "Amazon Fraud Detector",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "Amazon Fraud Detector automates the detection of potentially fraudulent online activities.",
        "use_cases": [
            "Flagging suspicious credit card sign-ups",
            "Identifying fake user accounts on forums",
            "Blocking promo code exploitation attempts"
        ],
        "related_services": [
            "DynamoDB",
            "SageMaker",
            "EventBridge"
        ]
    },
    {
        "id": 152,
        "name": "Kendra",
        "full_name": "Amazon Kendra",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon Kendra is an intelligent search service powered by machine learning.",
        "use_cases": [
            "Searching corporate wiki sites",
            "Retrieving answers from product manuals",
            "Indexing complex legal document vaults"
        ],
        "related_services": [
            "S3",
            "Bedrock",
            "IAM"
        ]
    },
    {
        "id": 153,
        "name": "CodeWhisperer",
        "full_name": "Amazon CodeWhisperer",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "Amazon CodeWhisperer generates real-time code suggestions in your code editor.",
        "use_cases": [
            "Writing unit test scripts faster",
            "Autocomplete application library boilerplate",
            "Suggesting secure code pattern alternatives"
        ],
        "related_services": [
            "IAM Identity Center",
            "Cloud9",
            "CodePipeline"
        ]
    },
    {
        "id": 154,
        "name": "DeepRacer",
        "full_name": "AWS DeepRacer",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "AWS DeepRacer is a 1/18th scale autonomous car driven by reinforcement learning.",
        "use_cases": [
            "Learning reinforcement learning basics practically",
            "Participating in global developer races",
            "Testing autonomous driving scripts online"
        ],
        "related_services": [
            "SageMaker",
            "RoboMaker",
            "S3"
        ]
    },
    {
        "id": 155,
        "name": "Panorama",
        "full_name": "AWS Panorama",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "AWS Panorama brings computer vision to local on-premises camera networks.",
        "use_cases": [
            "Tracking foot traffic in retail stores",
            "Monitoring production line quality flags",
            "Checking warehouse safety boundary rules"
        ],
        "related_services": [
            "S3",
            "IoT Core",
            "IAM"
        ]
    },
    {
        "id": 156,
        "name": "Monitron",
        "full_name": "Amazon Monitron",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "Amazon Monitron is an end-to-end system that detects abnormal machine behavior.",
        "use_cases": [
            "Predicting bearing failures in factory motors",
            "Monitoring climate pump vibration patterns",
            "Scheduling preventative system repairs automatically"
        ],
        "related_services": [
            "S3",
            "Kinesis",
            "SNS"
        ]
    },
    {
        "id": 157,
        "name": "Lookout for Equipment",
        "full_name": "Amazon Lookout for Equipment",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "Amazon Lookout for Equipment analyzes industrial sensor data to detect anomalies.",
        "use_cases": [
            "Monitoring turbine data points for leaks",
            "Alerting on anomalous compressor heating",
            "Reducing production machinery downtime"
        ],
        "related_services": [
            "S3",
            "IoT SiteWise",
            "SNS"
        ]
    },
    {
        "id": 158,
        "name": "Lookout for Vision",
        "full_name": "Amazon Lookout for Vision",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon Lookout for Vision uses computer vision to find defects in products.",
        "use_cases": [
            "Spotting surface cracks on circuit boards",
            "Checking product package wrap seals",
            "Automating camera quality inspections"
        ],
        "related_services": [
            "S3",
            "IoT Core",
            "Lambda"
        ]
    },
    {
        "id": 159,
        "name": "Lookout for Metrics",
        "full_name": "Amazon Lookout for Metrics",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon Lookout for Metrics detects anomalies in business and operational metrics.",
        "use_cases": [
            "Flagging drops in app sign-up numbers",
            "Detecting spikes in user error rates",
            "Alerting on abnormal sales changes"
        ],
        "related_services": [
            "S3",
            "Redshift",
            "SNS"
        ]
    },
    {
        "id": 160,
        "name": "Augmented AI",
        "full_name": "Amazon Augmented AI",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "Amazon Augmented AI provides human review of machine learning prediction systems.",
        "use_cases": [
            "Checking low-confidence document text extractions",
            "Auditing image moderation safety flags",
            "Validating translation records manually"
        ],
        "related_services": [
            "SageMaker",
            "S3",
            "Cognito"
        ]
    },
    {
        "id": 161,
        "name": "Ground Truth",
        "full_name": "Amazon SageMaker Ground Truth",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon SageMaker Ground Truth builds highly accurate training datasets with labelers.",
        "use_cases": [
            "Labeling training images for bounding boxes",
            "Categorizing text logs for sentiment databases",
            "Drawing outline masks on video frames"
        ],
        "related_services": [
            "SageMaker",
            "S3",
            "Cognito"
        ]
    },
    {
        "id": 162,
        "name": "SageMaker Studio",
        "full_name": "Amazon SageMaker Studio",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon SageMaker Studio is a web-based visual interface for machine learning.",
        "use_cases": [
            "Writing model training scripts in notebooks",
            "Tracking project training runs visually",
            "Deploying hosting endpoints from dashboards"
        ],
        "related_services": [
            "SageMaker",
            "EFS",
            "VPC"
        ]
    },
    {
        "id": 163,
        "name": "SageMaker Autopilot",
        "full_name": "Amazon SageMaker Autopilot",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "Amazon SageMaker Autopilot automatically trains and tunes machine learning models.",
        "use_cases": [
            "Building regression models from CSV tables",
            "Finding optimal neural network hyper-parameters",
            "Evaluating model training accuracy reports"
        ],
        "related_services": [
            "SageMaker",
            "S3",
            "Athena"
        ]
    },
    {
        "id": 164,
        "name": "SageMaker Pipelines",
        "full_name": "Amazon SageMaker Pipelines",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon SageMaker Pipelines is an easy-to-use CI/CD service for machine learning.",
        "use_cases": [
            "Automating data preparation execution runs",
            "Scheduling recurring model retraining tasks",
            "Deploying vetted models to production"
        ],
        "related_services": [
            "SageMaker",
            "CodePipeline",
            "S3"
        ]
    },
    {
        "id": 165,
        "name": "SageMaker Feature Store",
        "full_name": "Amazon SageMaker Feature Store",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "Amazon SageMaker Feature Store is a repository to store and share model features.",
        "use_cases": [
            "Sharing calculated database data variables across teams",
            "Retrieving real-time inference feature states",
            "Maintaining historical feature version logs"
        ],
        "related_services": [
            "SageMaker",
            "DynamoDB",
            "S3"
        ]
    },
    {
        "id": 166,
        "name": "SageMaker Model Monitor",
        "full_name": "Amazon SageMaker Model Monitor",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "Amazon SageMaker Model Monitor monitors machine learning model quality in production.",
        "use_cases": [
            "Detecting feature drift in live requests",
            "Flagging shifts in database input distributions",
            "Sending warnings on model accuracy drops"
        ],
        "related_services": [
            "SageMaker",
            "S3",
            "CloudWatch"
        ]
    },
    {
        "id": 167,
        "name": "SageMaker Clarify",
        "full_name": "Amazon SageMaker Clarify",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "Amazon SageMaker Clarify detects bias in ML models and explains predictions.",
        "use_cases": [
            "Auditing models for demographic bias profiles",
            "Explaining prediction outcomes to regulators",
            "Analyzing feature importance weights in charts"
        ],
        "related_services": [
            "SageMaker",
            "S3",
            "QuickSight"
        ]
    },
    {
        "id": 168,
        "name": "Trainium",
        "full_name": "AWS Trainium",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "AWS Trainium is a machine learning acceleration chip for model training.",
        "use_cases": [
            "Reducing training costs for large models",
            "Scaling deep learning cluster nodes",
            "Running model pre-training jobs"
        ],
        "related_services": [
            "EC2",
            "SageMaker",
            "ParallelCluster"
        ]
    },
    {
        "id": 169,
        "name": "Inferentia",
        "full_name": "AWS Inferentia",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "AWS Inferentia chips deliver high performance machine learning inference.",
        "use_cases": [
            "Hosting live translation services",
            "Running image generation endpoints",
            "Optimizing model hosting budgets"
        ],
        "related_services": [
            "EC2",
            "SageMaker",
            "EKS"
        ]
    },
    {
        "id": 170,
        "name": "Bedrock Knowledge Bases",
        "full_name": "Amazon Bedrock Knowledge Bases",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon Bedrock Knowledge Bases connect foundation models to data sources.",
        "use_cases": [
            "Implementing Retrieval-Augmented Generation systems",
            "Querying proprietary company wikis using AI",
            "Exposing secure chatbot context tunnels"
        ],
        "related_services": [
            "Bedrock",
            "OpenSearch Serverless",
            "S3"
        ]
    },
    {
        "id": 171,
        "name": "Transcribe",
        "full_name": "Amazon Transcribe",
        "category": "ML/AI",
        "difficulty": "beginner",
        "description": "Amazon Transcribe uses speech-to-text models to create transcripts of audio files.",
        "use_cases": [
            "Generating captions for video recordings",
            "Transcribing client phone support conversations",
            "Creating text records of meetings"
        ],
        "related_services": [
            "S3",
            "Comprehend",
            "Polly"
        ]
    },
    {
        "id": 172,
        "name": "Comprehend Medical",
        "full_name": "Amazon Comprehend Medical",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "Amazon Comprehend Medical extracts health data from unstructured medical text.",
        "use_cases": [
            "Identifying drug names in doctor notes",
            "Extracting dosage rules from prescriptions",
            "Anonymizing patient medical history files"
        ],
        "related_services": [
            "Comprehend",
            "S3",
            "Transcribe"
        ]
    },
    {
        "id": 173,
        "name": "HealthScribe",
        "full_name": "AWS HealthScribe",
        "category": "ML/AI",
        "difficulty": "advanced",
        "description": "AWS HealthScribe generates clinical notes from patient-clinician conversations.",
        "use_cases": [
            "Transcribing doctor visits into logs",
            "Summarizing clinical discussions into summaries",
            "Formatting medical history forms automatically"
        ],
        "related_services": [
            "S3",
            "Transcribe",
            "Bedrock"
        ]
    },
    {
        "id": 174,
        "name": "Q Business",
        "full_name": "Amazon Q Business",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon Q Business is a generative AI assistant for enterprise business tasks.",
        "use_cases": [
            "Answering policy questions from HR PDFs",
            "Drafting corporate emails from notes",
            "Summarizing long meeting logs"
        ],
        "related_services": [
            "Bedrock",
            "Kendra",
            "S3"
        ]
    },
    {
        "id": 175,
        "name": "Bedrock Agents",
        "full_name": "Amazon Bedrock Agents",
        "category": "ML/AI",
        "difficulty": "intermediate",
        "description": "Amazon Bedrock Agents execute multi-step tasks across company systems.",
        "use_cases": [
            "Processing custom refund requests automatically",
            "Updating inventory databases based on chats",
            "Booking business flights using AI"
        ],
        "related_services": [
            "Bedrock",
            "Lambda",
            "DynamoDB"
        ]
    },
    {
        "id": 176,
        "name": "Athena",
        "full_name": "Amazon Athena",
        "category": "Analytics",
        "difficulty": "beginner",
        "description": "Amazon Athena is an interactive query service to analyze data in S3 using SQL.",
        "use_cases": [
            "Querying server access logs on S3",
            "Analyzing ad-hoc business report tables",
            "Running data warehouse queries on CSVs"
        ],
        "related_services": [
            "S3",
            "Glue",
            "QuickSight"
        ]
    },
    {
        "id": 177,
        "name": "EMR",
        "full_name": "Amazon EMR",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "Amazon EMR is an industry-leading cloud big data platform for processing data.",
        "use_cases": [
            "Running Spark jobs on massive datasets",
            "Processing Hadoop workloads across instances",
            "Executing distributed graph analysis tasks"
        ],
        "related_services": [
            "EC2",
            "S3",
            "Glue"
        ]
    },
    {
        "id": 178,
        "name": "Kinesis Data Streams",
        "full_name": "Amazon Kinesis Data Streams",
        "category": "Analytics",
        "difficulty": "intermediate",
        "description": "Amazon Kinesis Data Streams collects and processes large streams of data records.",
        "use_cases": [
            "Capturing website clickstream metrics live",
            "Ingesting game telemetry data arrays",
            "Processing app error logs in real-time"
        ],
        "related_services": [
            "Lambda",
            "DynamoDB",
            "Kinesis Data Firehose"
        ]
    },
    {
        "id": 179,
        "name": "Kinesis Data Firehose",
        "full_name": "Amazon Data Firehose",
        "category": "Analytics",
        "difficulty": "beginner",
        "description": "Amazon Data Firehose loads streaming data into data lakes and analytics services.",
        "use_cases": [
            "Writing application logs directly to S3",
            "Streaming sensor data arrays to Redshift",
            "Transforming data records before delivery"
        ],
        "related_services": [
            "S3",
            "Redshift",
            "OpenSearch"
        ]
    },
    {
        "id": 180,
        "name": "Kinesis Video Streams",
        "full_name": "Amazon Kinesis Video Streams",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "Amazon Kinesis Video Streams streams video from connected devices to AWS.",
        "use_cases": [
            "Streaming home security camera video feeds",
            "Feeding camera video to Rekognition engines",
            "Archiving video feeds for inspection"
        ],
        "related_services": [
            "S3",
            "Rekognition",
            "IAM"
        ]
    },
    {
        "id": 181,
        "name": "Kinesis Data Analytics",
        "full_name": "Amazon Managed Service for Apache Flink",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "Amazon Managed Service for Apache Flink transforms and analyzes streaming data.",
        "use_cases": [
            "Running SQL queries over active streams",
            "Calculating sliding-average metrics live",
            "Triggering alerts on sensor anomalies"
        ],
        "related_services": [
            "Kinesis Data Streams",
            "Lambda",
            "CloudWatch"
        ]
    },
    {
        "id": 182,
        "name": "Glue",
        "full_name": "AWS Glue",
        "category": "Analytics",
        "difficulty": "intermediate",
        "description": "AWS Glue is a serverless data integration service that makes it easy to prepare data.",
        "use_cases": [
            "Running ETL scripts on databases",
            "Discovering database schemas automatically",
            "Cataloging files on S3 buckets"
        ],
        "related_services": [
            "S3",
            "Athena",
            "Redshift"
        ]
    },
    {
        "id": 183,
        "name": "Glue DataBrew",
        "full_name": "AWS Glue DataBrew",
        "category": "Analytics",
        "difficulty": "beginner",
        "description": "AWS Glue DataBrew is a visual data preparation tool to clean datasets.",
        "use_cases": [
            "Cleaning columns in Excel files visually",
            "Replacing empty dataset values with averages",
            "Formatting database dates before analysis"
        ],
        "related_services": [
            "Glue",
            "S3",
            "Athena"
        ]
    },
    {
        "id": 184,
        "name": "Lake Formation",
        "full_name": "AWS Lake Formation",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "AWS Lake Formation makes it easy to set up a secure data lake in days.",
        "use_cases": [
            "Managing central security permissions for S3",
            "Enforcing database column-level access rules",
            "Cleaning duplicate entries in data lakes"
        ],
        "related_services": [
            "S3",
            "Glue",
            "Athena"
        ]
    },
    {
        "id": 185,
        "name": "QuickSight",
        "full_name": "Amazon QuickSight",
        "category": "Analytics",
        "difficulty": "beginner",
        "description": "Amazon QuickSight is a fast, cloud-powered business intelligence service.",
        "use_cases": [
            "Building interactive charts for dashboards",
            "Visualizing financial results in reports",
            "Sharing sales metrics with managers"
        ],
        "related_services": [
            "Athena",
            "Redshift",
            "RDS"
        ]
    },
    {
        "id": 186,
        "name": "OpenSearch Service",
        "full_name": "Amazon OpenSearch Service",
        "category": "Analytics",
        "difficulty": "intermediate",
        "description": "Amazon OpenSearch Service makes it easy to perform interactive log analytics.",
        "use_cases": [
            "Indexing application log folders for search",
            "Building search bars on shopping sites",
            "Monitoring application health dashboard graphs"
        ],
        "related_services": [
            "Kinesis Data Firehose",
            "S3",
            "CloudWatch"
        ]
    },
    {
        "id": 187,
        "name": "MSK",
        "full_name": "Amazon Managed Streaming for Apache Kafka",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "Amazon MSK runs fully managed Apache Kafka clusters to build stream applications.",
        "use_cases": [
            "Migrating Kafka messaging systems to AWS",
            "Exchanging messages between internal systems",
            "Running high-throughput event queues"
        ],
        "related_services": [
            "VPC",
            "IAM",
            "Kinesis"
        ]
    },
    {
        "id": 188,
        "name": "Data Pipeline",
        "full_name": "AWS Data Pipeline",
        "category": "Analytics",
        "difficulty": "intermediate",
        "description": "AWS Data Pipeline helps process and move data between different storage environments.",
        "use_cases": [
            "Scheduling daily database backups to S3",
            "Copying RDS tables to Redshift warehouses",
            "Running recurring cleanup scripts on logs"
        ],
        "related_services": [
            "S3",
            "RDS",
            "EC2"
        ]
    },
    {
        "id": 189,
        "name": "Clean Rooms",
        "full_name": "AWS Clean Rooms",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "AWS Clean Rooms helps companies collaborate on datasets without sharing raw data.",
        "use_cases": [
            "Analyzing advertising matches with partners",
            "Combining user statistics without privacy leaks",
            "Running SQL queries over restricted data"
        ],
        "related_services": [
            "S3",
            "Glue",
            "Athena"
        ]
    },
    {
        "id": 190,
        "name": "Entity Resolution",
        "full_name": "AWS Entity Resolution",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "AWS Entity Resolution matches and links related records across separate datasets.",
        "use_cases": [
            "Merging customer duplicate profile entries",
            "Linking transaction histories across systems",
            "Cleaning address lists for shipping"
        ],
        "related_services": [
            "Glue",
            "S3",
            "Redshift"
        ]
    },
    {
        "id": 191,
        "name": "DataZone",
        "full_name": "AWS DataZone",
        "category": "Analytics",
        "difficulty": "intermediate",
        "description": "AWS DataZone catalogs, discovers, and shares data across organization boundaries.",
        "use_cases": [
            "Publishing business data assets to directories",
            "Requesting secure access to team datasets",
            "Auditing data usage across projects"
        ],
        "related_services": [
            "Glue",
            "Athena",
            "Redshift"
        ]
    },
    {
        "id": 192,
        "name": "Redshift Spectrum (Analytics)",
        "full_name": "Amazon Redshift Spectrum Analytics",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "Amazon Redshift Spectrum Analytics queries external tables in S3 data lakes.",
        "use_cases": [
            "Running joins across warehouse and S3 files",
            "Analyzing database archives on cold storage",
            "Generating reports from raw historical csvs"
        ],
        "related_services": [
            "Redshift",
            "S3",
            "Athena"
        ]
    },
    {
        "id": 193,
        "name": "EMR Serverless",
        "full_name": "Amazon EMR Serverless",
        "category": "Analytics",
        "difficulty": "intermediate",
        "description": "Amazon EMR Serverless runs big data frameworks without cluster management.",
        "use_cases": [
            "Executing Spark jobs on-demand",
            "Scaling analytics processes dynamically",
            "Reducing developer overhead for big data"
        ],
        "related_services": [
            "EMR",
            "S3",
            "Glue"
        ]
    },
    {
        "id": 194,
        "name": "Athena Federated Query",
        "full_name": "Amazon Athena Federated Query",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "Amazon Athena Federated Query queries data across relational, NoSQL, and custom sources.",
        "use_cases": [
            "Querying RDS and DynamoDB with one SQL",
            "Analyzing data stored in external database systems",
            "Generating unified reports from disparate tables"
        ],
        "related_services": [
            "Athena",
            "RDS",
            "DynamoDB"
        ]
    },
    {
        "id": 195,
        "name": "OpenSearch Serverless",
        "full_name": "Amazon OpenSearch Serverless",
        "category": "Analytics",
        "difficulty": "intermediate",
        "description": "Amazon OpenSearch Serverless runs search and log analytics without clusters.",
        "use_cases": [
            "Hosting index search tools dynamically",
            "Monitoring application logs on-demand",
            "Reducing search infrastructure idle costs"
        ],
        "related_services": [
            "OpenSearch Service",
            "S3",
            "IAM"
        ]
    },
    {
        "id": 196,
        "name": "MSK Serverless",
        "full_name": "Amazon MSK Serverless",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "Amazon MSK Serverless automatically provisions and scales Kafka capacity.",
        "use_cases": [
            "Running real-time streaming pipelines easily",
            "Handling variable messaging load spikes",
            "Optimizing Apache Kafka resource budgets"
        ],
        "related_services": [
            "MSK",
            "VPC",
            "IAM"
        ]
    },
    {
        "id": 197,
        "name": "Glue Elastic Views",
        "full_name": "AWS Glue Elastic Views",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "AWS Glue Elastic Views combines and replicates data across multiple stores.",
        "use_cases": [
            "Creating materialized views of database records",
            "Syncing SQL changes to elasticsearch indexes",
            "Combining DynamoDB data with S3 folders"
        ],
        "related_services": [
            "Glue",
            "DynamoDB",
            "OpenSearch"
        ]
    },
    {
        "id": 198,
        "name": "Glue Schema Registry",
        "full_name": "AWS Glue Schema Registry",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "AWS Glue Schema Registry validates and controls evolution of streaming schemas.",
        "use_cases": [
            "Enforcing data structures in Kafka streams",
            "Validating event records in Kinesis queues",
            "Managing message formats across applications"
        ],
        "related_services": [
            "Glue",
            "MSK",
            "Kinesis"
        ]
    },
    {
        "id": 199,
        "name": "Data Exchange",
        "full_name": "AWS Data Exchange",
        "category": "Analytics",
        "difficulty": "beginner",
        "description": "AWS Data Exchange makes it easy to find and use third-party data in the cloud.",
        "use_cases": [
            "Subscribing to global weather datasets",
            "Downloading financial markets historical files",
            "Integrating demographic research files into apps"
        ],
        "related_services": [
            "S3",
            "Athena",
            "Redshift"
        ]
    },
    {
        "id": 200,
        "name": "Kinesis Client Library",
        "full_name": "Kinesis Client Library",
        "category": "Analytics",
        "difficulty": "intermediate",
        "description": "Kinesis Client Library simplifies writing applications to consume stream data.",
        "use_cases": [
            "Building custom consumer microservices",
            "Scaling message processor pools automatically",
            "Tracking read offsets in stream records"
        ],
        "related_services": [
            "Kinesis Data Streams",
            "EC2",
            "DynamoDB"
        ]
    },
    {
        "id": 201,
        "name": "EMR on EKS",
        "full_name": "Amazon EMR on EKS",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "Amazon EMR on EKS runs big data frameworks on shared Kubernetes infrastructure.",
        "use_cases": [
            "Running Spark jobs in container pods",
            "Consolidating compute resources across teams",
            "Managing data pipelines using Kubernetes tools"
        ],
        "related_services": [
            "EMR",
            "EKS",
            "S3"
        ]
    },
    {
        "id": 202,
        "name": "Clean Rooms Differential Privacy",
        "full_name": "AWS Clean Rooms Differential Privacy",
        "category": "Analytics",
        "difficulty": "advanced",
        "description": "AWS Clean Rooms Differential Privacy mathematically protects user privacy in queries.",
        "use_cases": [
            "Hiding individual records in analytics",
            "Obfuscating sensitive healthcare telemetry tables",
            "Meeting privacy rules in collaborative data"
        ],
        "related_services": [
            "Clean Rooms",
            "S3",
            "Athena"
        ]
    },
    {
        "id": 203,
        "name": "Glue Data Catalog",
        "full_name": "AWS Glue Data Catalog",
        "category": "Analytics",
        "difficulty": "intermediate",
        "description": "AWS Glue Data Catalog is a persistent metadata store for database tables.",
        "use_cases": [
            "Sharing database tables with Athena queries",
            "Tracking schema versions for ETL processes",
            "Mapping S3 file structures visually"
        ],
        "related_services": [
            "Glue",
            "Athena",
            "Redshift"
        ]
    },
    {
        "id": 204,
        "name": "Managed Service for Prometheus",
        "full_name": "Amazon Managed Service for Prometheus",
        "category": "Analytics",
        "difficulty": "intermediate",
        "description": "Amazon Managed Service for Prometheus monitors container metrics at scale.",
        "use_cases": [
            "Tracking server performance metrics in pods",
            "Ingesting high-volume system telemetry datasets",
            "Visualizing host memory usage charts"
        ],
        "related_services": [
            "EKS",
            "Managed Grafana",
            "VPC"
        ]
    },
    {
        "id": 205,
        "name": "Managed Service for Grafana",
        "full_name": "Amazon Managed Service for Grafana",
        "category": "Analytics",
        "difficulty": "beginner",
        "description": "Amazon Managed Service for Grafana visualizes operational metrics and logs.",
        "use_cases": [
            "Creating charts for infrastructure reviews",
            "Building system health monitoring screens",
            "Analyzing application error patterns visually"
        ],
        "related_services": [
            "Managed Prometheus",
            "CloudWatch",
            "IAM"
        ]
    },
    {
        "id": 206,
        "name": "CodePipeline",
        "full_name": "AWS CodePipeline",
        "category": "DevOps",
        "difficulty": "beginner",
        "description": "AWS CodePipeline automates release pipelines for fast and reliable updates.",
        "use_cases": [
            "Deploying code commits to ECS servers",
            "Scheduling tests before production release",
            "Triggering site builds from git changes"
        ],
        "related_services": [
            "CodeBuild",
            "CodeDeploy",
            "GitHub"
        ]
    },
    {
        "id": 207,
        "name": "CodeBuild",
        "full_name": "AWS CodeBuild",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS CodeBuild compiles source code, runs tests, and produces software packages.",
        "use_cases": [
            "Compiling Java binaries from repositories",
            "Building Docker images for container registries",
            "Running unit tests on pull requests"
        ],
        "related_services": [
            "ECR",
            "CodePipeline",
            "S3"
        ]
    },
    {
        "id": 208,
        "name": "CodeDeploy",
        "full_name": "AWS CodeDeploy",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS CodeDeploy automates code deployments to any instance, including EC2.",
        "use_cases": [
            "Updating backend servers without downtime",
            "Rolling back failed deployment processes",
            "Running blue-green deployment container pools"
        ],
        "related_services": [
            "EC2",
            "ECS",
            "Lambda"
        ]
    },
    {
        "id": 209,
        "name": "CodeCommit",
        "full_name": "AWS CodeCommit",
        "category": "DevOps",
        "difficulty": "beginner",
        "description": "AWS CodeCommit is a secure, highly scalable, managed source control service.",
        "use_cases": [
            "Storing application repository files securely",
            "Collaborating on project code updates",
            "Managing development branch git tags"
        ],
        "related_services": [
            "IAM",
            "CodePipeline",
            "KMS"
        ]
    },
    {
        "id": 210,
        "name": "CodeArtifact",
        "full_name": "AWS CodeArtifact",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS CodeArtifact is a secure, highly available artifact repository service.",
        "use_cases": [
            "Caching internal Python package libraries",
            "Hosting company npm package registries",
            "Sharing shared libraries across projects"
        ],
        "related_services": [
            "IAM",
            "CodeBuild",
            "KMS"
        ]
    },
    {
        "id": 211,
        "name": "CloudFormation",
        "full_name": "AWS CloudFormation",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS CloudFormation models and provisions third-party resources using templates.",
        "use_cases": [
            "Deploying entire environments using code",
            "Standardizing server network configurations",
            "Tracking infrastructure updates via templates"
        ],
        "related_services": [
            "VPC",
            "EC2",
            "IAM"
        ]
    },
    {
        "id": 212,
        "name": "CDK",
        "full_name": "AWS Cloud Development Kit",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS Cloud Development Kit defines cloud infrastructure using programming languages.",
        "use_cases": [
            "Writing infrastructure stacks in TypeScript",
            "Deploying application resources from terminals",
            "Reusing standard server pattern classes"
        ],
        "related_services": [
            "CloudFormation",
            "IAM",
            "S3"
        ]
    },
    {
        "id": 213,
        "name": "SAM",
        "full_name": "AWS Serverless Application Model",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS Serverless Application Model is an open-source framework for building serverless apps.",
        "use_cases": [
            "Testing Lambda APIs locally on machines",
            "Deploying API Gateway projects using YAML",
            "Configuring serverless resource stacks easily"
        ],
        "related_services": [
            "Lambda",
            "API Gateway",
            "CloudFormation"
        ]
    },
    {
        "id": 214,
        "name": "Systems Manager",
        "full_name": "AWS Systems Manager",
        "category": "DevOps",
        "difficulty": "beginner",
        "description": "AWS Systems Manager provides a central interface to manage cloud resources.",
        "use_cases": [
            "Grouping server resources by tags",
            "Viewing system health alerts visually",
            "Tracking patches across instance fleets"
        ],
        "related_services": [
            "EC2",
            "Config",
            "CloudWatch"
        ]
    },
    {
        "id": 215,
        "name": "OpsWorks",
        "full_name": "AWS OpsWorks",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "AWS OpsWorks is a configuration management service that uses Chef or Puppet.",
        "use_cases": [
            "Automating server setup using Chef recipes",
            "Enforcing uniform operating system settings",
            "Scaling server fleets based on configurations"
        ],
        "related_services": [
            "EC2",
            "VPC",
            "IAM"
        ]
    },
    {
        "id": 216,
        "name": "X-Ray",
        "full_name": "AWS X-Ray",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "AWS X-Ray helps developers analyze and debug distributed applications.",
        "use_cases": [
            "Tracing HTTP requests through microservices",
            "Identifying database database query latency bugs",
            "Mapping application service call flows"
        ],
        "related_services": [
            "Lambda",
            "ALB",
            "CloudWatch"
        ]
    },
    {
        "id": 217,
        "name": "CodeStar",
        "full_name": "AWS CodeStar",
        "category": "DevOps",
        "difficulty": "beginner",
        "description": "AWS CodeStar lets you quickly develop, build, and deploy applications on AWS.",
        "use_cases": [
            "Starting new projects with templates",
            "Managing development boards and tasks",
            "Connecting code repos to pipeline setups"
        ],
        "related_services": [
            "CodePipeline",
            "Cloud9",
            "IAM"
        ]
    },
    {
        "id": 218,
        "name": "Cloud9",
        "full_name": "AWS Cloud9",
        "category": "DevOps",
        "difficulty": "beginner",
        "description": "AWS Cloud9 is a cloud-based integrated development environment.",
        "use_cases": [
            "Writing code directly inside browsers",
            "Sharing terminal sessions for peer review",
            "Developing applications on remote servers"
        ],
        "related_services": [
            "EC2",
            "VPC",
            "IAM"
        ]
    },
    {
        "id": 219,
        "name": "CloudShell",
        "full_name": "AWS CloudShell",
        "category": "DevOps",
        "difficulty": "beginner",
        "description": "AWS CloudShell is a browser-based shell with command-line access to AWS.",
        "use_cases": [
            "Running AWS CLI scripts from browsers",
            "Uploading configuration files to workspaces",
            "Testing system APIs using default credentials"
        ],
        "related_services": [
            "IAM",
            "S3",
            "CloudWatch"
        ]
    },
    {
        "id": 220,
        "name": "CodeGuru",
        "full_name": "Amazon CodeGuru",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "Amazon CodeGuru analyzes code quality and profiles application performance.",
        "use_cases": [
            "Finding security bugs in Java classes",
            "Optimizing CPU usage in Python code",
            "Automating code review pull request audits"
        ],
        "related_services": [
            "CodeCommit",
            "CodeBuild",
            "IAM"
        ]
    },
    {
        "id": 221,
        "name": "DevOps Guru",
        "full_name": "Amazon DevOps Guru",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "Amazon DevOps Guru uses machine learning to identify operational anomalies.",
        "use_cases": [
            "Detecting sudden spikes in database errors",
            "Alerting on memory exhaustion trends",
            "Recommending solutions for system failures"
        ],
        "related_services": [
            "CloudWatch",
            "CloudTrail",
            "Config"
        ]
    },
    {
        "id": 222,
        "name": "FIS",
        "full_name": "AWS Fault Injection Service",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "AWS Fault Injection Service runs controlled chaos engineering experiments on AWS.",
        "use_cases": [
            "Simulating network failures on servers",
            "Terminating active compute nodes randomly",
            "Testing failover speeds of load balancers"
        ],
        "related_services": [
            "EC2",
            "RDS",
            "CloudWatch"
        ]
    },
    {
        "id": 223,
        "name": "Resilience Hub",
        "full_name": "AWS Resilience Hub",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "AWS Resilience Hub assesses application resilience posture against outages.",
        "use_cases": [
            "Measuring recovery time targets for setups",
            "Identifying single points of failure",
            "Testing application recovery steps automatically"
        ],
        "related_services": [
            "CloudFormation",
            "Config",
            "CloudWatch"
        ]
    },
    {
        "id": 224,
        "name": "Launch Wizard",
        "full_name": "AWS Launch Wizard",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS Launch Wizard guides sizing, configuring, and deploying enterprise applications.",
        "use_cases": [
            "Deploying SQL Server cluster structures",
            "Setting up SAP systems using guidelines",
            "Calculating infrastructure size estimates automatically"
        ],
        "related_services": [
            "EC2",
            "VPC",
            "EBS"
        ]
    },
    {
        "id": 225,
        "name": "License Manager",
        "full_name": "AWS License Manager",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS License Manager manages software licenses from vendors across AWS.",
        "use_cases": [
            "Tracking Microsoft software licenses in use",
            "Restricting core usage to license terms",
            "Auditing license compliance statuses automatically"
        ],
        "related_services": [
            "EC2",
            "Dedicated Hosts",
            "Config"
        ]
    },
    {
        "id": 226,
        "name": "Service Catalog",
        "full_name": "AWS Service Catalog",
        "category": "DevOps",
        "difficulty": "beginner",
        "description": "AWS Service Catalog creates and manages catalogs of IT services that are approved.",
        "use_cases": [
            "Providing pre-configured servers to developers",
            "Enforcing database templates across accounts",
            "Managing user access to resource budgets"
        ],
        "related_services": [
            "IAM",
            "CloudFormation",
            "Organizations"
        ]
    },
    {
        "id": 227,
        "name": "Proton",
        "full_name": "AWS Proton",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "AWS Proton is a fully managed delivery service for container and serverless apps.",
        "use_cases": [
            "Defining container deployment templates centrally",
            "Managing microservice updates across teams",
            "Enforcing uniform tag standards globally"
        ],
        "related_services": [
            "ECS",
            "CodePipeline",
            "CloudFormation"
        ]
    },
    {
        "id": 228,
        "name": "App2Container",
        "full_name": "AWS App2Container",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS App2Container containerizes existing .NET and Java applications.",
        "use_cases": [
            "Converting old server apps to container files",
            "Deploying legacy apps to ECS automatically",
            "Building ECR upload package files"
        ],
        "related_services": [
            "ECS",
            "ECR",
            "EKS"
        ]
    },
    {
        "id": 229,
        "name": "CloudFormation StackSets",
        "full_name": "AWS CloudFormation StackSets",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "AWS CloudFormation StackSets deploy templates across multiple accounts and regions.",
        "use_cases": [
            "Enabling security monitoring across organization profiles",
            "Creating baseline subnets in new regions",
            "Managing configuration stacks centrally"
        ],
        "related_services": [
            "CloudFormation",
            "Organizations",
            "IAM"
        ]
    },
    {
        "id": 230,
        "name": "CloudFormation Guard",
        "full_name": "AWS CloudFormation Guard",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "AWS CloudFormation Guard evaluates resource templates for compliance checks.",
        "use_cases": [
            "Validating that EBS volumes are encrypted",
            "Blocking public bucket templates in builds",
            "Enforcing network security design rules"
        ],
        "related_services": [
            "CloudFormation",
            "Config",
            "IAM"
        ]
    },
    {
        "id": 231,
        "name": "CDK Pipelines",
        "full_name": "AWS CDK Pipelines",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "AWS CDK Pipelines is a construct library for continuous delivery of CDK apps.",
        "use_cases": [
            "Deploying multi-region stacks from commits",
            "Automating stack updates on package changes",
            "Testing cloud architecture builds automatically"
        ],
        "related_services": [
            "CDK",
            "CodePipeline",
            "CodeBuild"
        ]
    },
    {
        "id": 232,
        "name": "Systems Manager Parameter Store",
        "full_name": "AWS Systems Manager Parameter Store",
        "category": "DevOps",
        "difficulty": "beginner",
        "description": "AWS Systems Manager Parameter Store provides secure configuration database management.",
        "use_cases": [
            "Storing API connection strings securely",
            "Sharing database usernames across Lambda codes",
            "Retrieving parameters during server boots"
        ],
        "related_services": [
            "Systems Manager",
            "KMS",
            "IAM"
        ]
    },
    {
        "id": 233,
        "name": "Systems Manager Session Manager",
        "full_name": "AWS Systems Manager Session Manager",
        "category": "DevOps",
        "difficulty": "beginner",
        "description": "AWS Systems Manager Session Manager controls access to shell systems via APIs.",
        "use_cases": [
            "Logging terminal commands executed on servers",
            "Connecting to private VPC nodes remotely",
            "Restricting server login access via IAM"
        ],
        "related_services": [
            "Systems Manager",
            "IAM",
            "EC2"
        ]
    },
    {
        "id": 234,
        "name": "Systems Manager Patch Manager",
        "full_name": "AWS Systems Manager Patch Manager",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS Systems Manager Patch Manager automates patching operating systems on EC2.",
        "use_cases": [
            "Scheduling monthly security patch runs",
            "Scanning server fleets for missing updates",
            "Generating patch compliance dashboard reports"
        ],
        "related_services": [
            "Systems Manager",
            "EC2",
            "Config"
        ]
    },
    {
        "id": 235,
        "name": "Systems Manager Run Command",
        "full_name": "AWS Systems Manager Run Command",
        "category": "DevOps",
        "difficulty": "beginner",
        "description": "AWS Systems Manager Run Command executes shell scripts remotely on servers.",
        "use_cases": [
            "Installing software agents on many instances",
            "Resetting system settings across fleet nodes",
            "Collecting local log files dynamically"
        ],
        "related_services": [
            "Systems Manager",
            "EC2",
            "IAM"
        ]
    },
    {
        "id": 236,
        "name": "CodeGuru Reviewer",
        "full_name": "Amazon CodeGuru Reviewer",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "Amazon CodeGuru Reviewer scans source repositories for security bugs.",
        "use_cases": [
            "Checking pull requests for API bugs",
            "Flagging concurrency errors in java files",
            "Reviewing credentials leaked in scripts"
        ],
        "related_services": [
            "CodeGuru",
            "CodeCommit",
            "GitHub"
        ]
    },
    {
        "id": 237,
        "name": "CodeGuru Profiler",
        "full_name": "Amazon CodeGuru Profiler",
        "category": "DevOps",
        "difficulty": "advanced",
        "description": "Amazon CodeGuru Profiler monitors application runtime performance trends.",
        "use_cases": [
            "Finding functions that waste CPU cycles",
            "Analyzing heap allocations in production logs",
            "Reducing computing costs of applications"
        ],
        "related_services": [
            "CodeGuru",
            "EC2",
            "CloudWatch"
        ]
    },
    {
        "id": 238,
        "name": "AppConfig",
        "full_name": "AWS AppConfig",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS AppConfig deploys application configurations safely without server restarts.",
        "use_cases": [
            "Flipping feature flags in live environments",
            "Updating rate limit numbers dynamically",
            "Rolling back configurations if errors spike"
        ],
        "related_services": [
            "Systems Manager",
            "Lambda",
            "CloudWatch"
        ]
    },
    {
        "id": 239,
        "name": "Systems Manager State Manager",
        "full_name": "AWS Systems Manager State Manager",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS Systems Manager State Manager maintains defined configuration states on nodes.",
        "use_cases": [
            "Ensuring firewall agents remain active",
            "Verifying directory membership configuration details",
            "Fixing server configurations that drift"
        ],
        "related_services": [
            "Systems Manager",
            "EC2",
            "Config"
        ]
    },
    {
        "id": 240,
        "name": "Service Catalog AppRegistry",
        "full_name": "AWS Service Catalog AppRegistry",
        "category": "DevOps",
        "difficulty": "intermediate",
        "description": "AWS Service Catalog AppRegistry tracks applications and associated resource stacks.",
        "use_cases": [
            "Grouping cloud resources into clear projects",
            "Tracking infrastructure costs by business unit",
            "Mapping metadata tags across stack assets"
        ],
        "related_services": [
            "Service Catalog",
            "CloudFormation",
            "Cost Explorer"
        ]
    },
    {
        "id": 241,
        "name": "Lambda (Serverless)",
        "full_name": "AWS Lambda Serverless",
        "category": "Serverless",
        "difficulty": "beginner",
        "description": "AWS Lambda Serverless runs code packages dynamically on event triggers.",
        "use_cases": [
            "Running serverless backend endpoint APIs",
            "Processing file uploads automatically",
            "Executing scheduled data updates"
        ],
        "related_services": [
            "Lambda",
            "API Gateway",
            "S3"
        ]
    },
    {
        "id": 242,
        "name": "API Gateway REST",
        "full_name": "Amazon API Gateway REST API",
        "category": "Serverless",
        "difficulty": "intermediate",
        "description": "Amazon API Gateway REST API hosts serverless RESTful HTTP endpoints.",
        "use_cases": [
            "Configuring web API endpoints for clients",
            "Validating access tokens on API requests",
            "Throttling requests to backend endpoints"
        ],
        "related_services": [
            "API Gateway",
            "Lambda",
            "Cognito"
        ]
    },
    {
        "id": 243,
        "name": "API Gateway HTTP",
        "full_name": "Amazon API Gateway HTTP API",
        "category": "Serverless",
        "difficulty": "beginner",
        "description": "Amazon API Gateway HTTP API offers low-latency serverless endpoint hosting.",
        "use_cases": [
            "Building rapid serverless API backends",
            "Routing web hooks to Lambda functions",
            "Hosting simple CORS-enabled endpoints"
        ],
        "related_services": [
            "API Gateway",
            "Lambda",
            "IAM"
        ]
    },
    {
        "id": 244,
        "name": "API Gateway WebSocket",
        "full_name": "Amazon API Gateway WebSocket API",
        "category": "Serverless",
        "difficulty": "advanced",
        "description": "Amazon API Gateway WebSocket API maintains persistent connections for bidirectional APIs.",
        "use_cases": [
            "Building real-time chat application servers",
            "Streaming live server statistics to clients",
            "Pushing sports results notifications instantly"
        ],
        "related_services": [
            "API Gateway",
            "Lambda",
            "DynamoDB"
        ]
    },
    {
        "id": 245,
        "name": "DynamoDB On-Demand",
        "full_name": "Amazon DynamoDB On-Demand",
        "category": "Serverless",
        "difficulty": "beginner",
        "description": "Amazon DynamoDB On-Demand handles request scaling without throughput provisioning.",
        "use_cases": [
            "Hosting database tables with unknown traffic",
            "Paying only for actual read writes",
            "Failing safe during sudden viral spikes"
        ],
        "related_services": [
            "DynamoDB",
            "Lambda",
            "API Gateway"
        ]
    },
    {
        "id": 246,
        "name": "S3 Event Triggers",
        "full_name": "Amazon S3 Event Triggers",
        "category": "Serverless",
        "difficulty": "beginner",
        "description": "Amazon S3 Event Triggers execute serverless code immediately on upload.",
        "use_cases": [
            "Creating thumbnail images on uploads",
            "Ingesting transaction files on arrival",
            "Notifying staff when reports save"
        ],
        "related_services": [
            "S3",
            "Lambda",
            "SNS"
        ]
    },
    {
        "id": 247,
        "name": "Step Functions Standard",
        "full_name": "AWS Step Functions Standard Workflows",
        "category": "Serverless",
        "difficulty": "intermediate",
        "description": "AWS Step Functions Standard Workflows orchestrate long-running multi-step serverless tasks.",
        "use_cases": [
            "Coordinating multi-day order processing loops",
            "Managing automated machine training pipelines",
            "Orchestrating system backup verification scripts"
        ],
        "related_services": [
            "Lambda",
            "SNS",
            "DynamoDB"
        ]
    },
    {
        "id": 248,
        "name": "Step Functions Express",
        "full_name": "AWS Step Functions Express Workflows",
        "category": "Serverless",
        "difficulty": "advanced",
        "description": "AWS Step Functions Express Workflows handle high-volume rapid microservice coordination.",
        "use_cases": [
            "Orchestrating high-rate IoT data pipelines",
            "Processing payment transactions in milliseconds",
            "Validating web requests in flight"
        ],
        "related_services": [
            "Lambda",
            "API Gateway",
            "EventBridge"
        ]
    },
    {
        "id": 249,
        "name": "EventBridge",
        "full_name": "Amazon EventBridge",
        "category": "Serverless",
        "difficulty": "beginner",
        "description": "Amazon EventBridge routes event streams from various sources to targets.",
        "use_cases": [
            "Triggering functions on resource status edits",
            "Routing SaaS platform events to systems",
            "Filtering event streams using JSON patterns"
        ],
        "related_services": [
            "Lambda",
            "SQS",
            "SNS"
        ]
    },
    {
        "id": 250,
        "name": "EventBridge Pipes",
        "full_name": "Amazon EventBridge Pipes",
        "category": "Serverless",
        "difficulty": "intermediate",
        "description": "Amazon EventBridge Pipes create point-to-point integrations between sources and targets.",
        "use_cases": [
            "Streaming SQS messages to Lambda nodes",
            "Forwarding DynamoDB records directly to EventBridge",
            "Filtering event messages before delivery"
        ],
        "related_services": [
            "EventBridge",
            "SQS",
            "Lambda"
        ]
    },
    {
        "id": 251,
        "name": "EventBridge Scheduler",
        "full_name": "Amazon EventBridge Scheduler",
        "category": "Serverless",
        "difficulty": "beginner",
        "description": "Amazon EventBridge Scheduler executes tasks at custom scheduled times.",
        "use_cases": [
            "Running clean up scripts every morning",
            "Triggering database snapshots at midnight",
            "Scheduling one-off reminders for events"
        ],
        "related_services": [
            "EventBridge",
            "Lambda",
            "ECS"
        ]
    },
    {
        "id": 252,
        "name": "SQS",
        "full_name": "Amazon Simple Queue Service",
        "category": "Serverless",
        "difficulty": "beginner",
        "description": "Amazon Simple Queue Service is a managed message queue service.",
        "use_cases": [
            "Decoupling microservice process workloads",
            "Retrying failed task transactions safely",
            "Buffering database writes during spikes"
        ],
        "related_services": [
            "SNS",
            "Lambda",
            "EC2"
        ]
    },
    {
        "id": 253,
        "name": "SNS",
        "full_name": "Amazon Simple Notification Service",
        "category": "Serverless",
        "difficulty": "beginner",
        "description": "Amazon Simple Notification Service is a pub/sub messaging service.",
        "use_cases": [
            "Sending SMS alerts on system failures",
            "Publishing events to multiple queue receivers",
            "Notifying client apps via push alerts"
        ],
        "related_services": [
            "SQS",
            "Lambda",
            "SES"
        ]
    },
    {
        "id": 254,
        "name": "AppSync",
        "full_name": "AWS AppSync",
        "category": "Serverless",
        "difficulty": "intermediate",
        "description": "AWS AppSync implements secure, serverless GraphQL APIs globally.",
        "use_cases": [
            "Syncing real-time mobile app profiles",
            "Combining multiple data tables in one API",
            "Caching database queries at API gateways"
        ],
        "related_services": [
            "DynamoDB",
            "Lambda",
            "Cognito"
        ]
    },
    {
        "id": 255,
        "name": "IoT Core Serverless",
        "full_name": "AWS IoT Core Serverless Rules",
        "category": "Serverless",
        "difficulty": "intermediate",
        "description": "AWS IoT Core Serverless Rules process telemetry messages without servers.",
        "use_cases": [
            "Writing sensor data directly to tables",
            "Triggering SNS alerts on high heat",
            "Invoking Lambda code from device calls"
        ],
        "related_services": [
            "IoT Core",
            "Lambda",
            "DynamoDB"
        ]
    },
    {
        "id": 256,
        "name": "Lambda SnapStart",
        "full_name": "AWS Lambda SnapStart",
        "category": "Serverless",
        "difficulty": "advanced",
        "description": "AWS Lambda SnapStart improves startup performance of Java functions.",
        "use_cases": [
            "Reducing cold start times in Java APIs",
            "Enabling responsive Java serverless apps",
            "Optimizing interactive microsecond response systems"
        ],
        "related_services": [
            "Lambda",
            "API Gateway",
            "CloudWatch"
        ]
    },
    {
        "id": 257,
        "name": "Lambda Layers",
        "full_name": "AWS Lambda Layers",
        "category": "Serverless",
        "difficulty": "intermediate",
        "description": "AWS Lambda Layers package library dependencies to reuse across functions.",
        "use_cases": [
            "Sharing common database drivers across code",
            "Reducing deployment zip file package sizes",
            "Standardizing helper code modules centrally"
        ],
        "related_services": [
            "Lambda",
            "CDK",
            "CodeBuild"
        ]
    },
    {
        "id": 258,
        "name": "Lambda Power Tuning",
        "full_name": "AWS Lambda Power Tuning",
        "category": "Serverless",
        "difficulty": "intermediate",
        "description": "AWS Lambda Power Tuning automates performance optimization setups.",
        "use_cases": [
            "Finding optimal memory values for speed",
            "Reducing execution costs of functions",
            "Profiling execution patterns using charts"
        ],
        "related_services": [
            "Lambda",
            "Step Functions",
            "CloudWatch"
        ]
    },
    {
        "id": 259,
        "name": "Aurora Serverless v2",
        "full_name": "Amazon Aurora Serverless v2",
        "category": "Serverless",
        "difficulty": "intermediate",
        "description": "Amazon Aurora Serverless v2 scales database capacity dynamically in milliseconds.",
        "use_cases": [
            "Handling random traffic peaks on databases",
            "Reducing database costs during quiet nights",
            "Simplifying multi-tenant hosting schemas"
        ],
        "related_services": [
            "Aurora",
            "RDS Proxy",
            "KMS"
        ]
    },
    {
        "id": 260,
        "name": "Fargate Spot",
        "full_name": "AWS Fargate Spot",
        "category": "Serverless",
        "difficulty": "intermediate",
        "description": "AWS Fargate Spot runs container tasks on spare serverless capacity.",
        "use_cases": [
            "Running stateless container jobs at discounts",
            "Scaling background worker containers cheaply",
            "Processing non-critical batch file queues"
        ],
        "related_services": [
            "Fargate",
            "ECS",
            "ECR"
        ]
    },
    {
        "id": 261,
        "name": "Cognito User Pools (Serverless)",
        "full_name": "Amazon Cognito User Pools Serverless",
        "category": "Serverless",
        "difficulty": "intermediate",
        "description": "Amazon Cognito User Pools Serverless manages user registration profiles dynamically.",
        "use_cases": [
            "Handling user directory growth automatically",
            "Integrating federated social logins serverless",
            "Validating identity access tokens in APIs"
        ],
        "related_services": [
            "Cognito",
            "API Gateway",
            "Lambda"
        ]
    },
    {
        "id": 262,
        "name": "Timestream (Serverless DB)",
        "full_name": "Amazon Timestream Serverless",
        "category": "Serverless",
        "difficulty": "advanced",
        "description": "Amazon Timestream Serverless queries time-series data without database provisioning.",
        "use_cases": [
            "Ingesting massive click logs serverless",
            "Analyzing temperature sensor histories cheaply",
            "Generating network chart datasets dynamically"
        ],
        "related_services": [
            "Timestream",
            "IoT Core",
            "QuickSight"
        ]
    },
    {
        "id": 263,
        "name": "OpenSearch Serverless (Search)",
        "full_name": "Amazon OpenSearch Serverless Search",
        "category": "Serverless",
        "difficulty": "advanced",
        "description": "Amazon OpenSearch Serverless Search powers search operations without clusters.",
        "use_cases": [
            "Powering search bars without host management",
            "Indexing web article databases dynamically",
            "Optimizing log parsing hosting budgets"
        ],
        "related_services": [
            "OpenSearch Service",
            "S3",
            "IAM"
        ]
    },
    {
        "id": 264,
        "name": "Athena (Serverless Query)",
        "full_name": "Amazon Athena Serverless Query",
        "category": "Serverless",
        "difficulty": "beginner",
        "description": "Amazon Athena Serverless Query executes SQL searches over S3 directories.",
        "use_cases": [
            "Querying raw log files without imports",
            "Analyzing CSV dataset outputs easily",
            "Running ad-hoc database reports cheaply"
        ],
        "related_services": [
            "Athena",
            "S3",
            "Glue"
        ]
    },
    {
        "id": 265,
        "name": "EventBridge Schema Registry",
        "full_name": "Amazon EventBridge Schema Registry",
        "category": "Serverless",
        "difficulty": "advanced",
        "description": "Amazon EventBridge Schema Registry stores event structures to generate code bindings.",
        "use_cases": [
            "Downloading event classes in IDE editors",
            "Tracking changes to system event structures",
            "Enforcing uniform message schemas serverless"
        ],
        "related_services": [
            "EventBridge",
            "CDK",
            "CodePipeline"
        ]
    },
    {
        "id": 266,
        "name": "ECS",
        "full_name": "Amazon Elastic Container Service",
        "category": "Containers",
        "difficulty": "beginner",
        "description": "Amazon Elastic Container Service runs highly secure, reliable containerized applications.",
        "use_cases": [
            "Hosting microservice API applications",
            "Scaling web server container pools",
            "Running background queue worker programs"
        ],
        "related_services": [
            "ECR",
            "Fargate",
            "ELB"
        ]
    },
    {
        "id": 267,
        "name": "EKS",
        "full_name": "Amazon Elastic Kubernetes Service",
        "category": "Containers",
        "difficulty": "advanced",
        "description": "Amazon Elastic Kubernetes Service runs Kubernetes clusters in the cloud.",
        "use_cases": [
            "Hosting standard Kubernetes application microservices",
            "Managing container deployments using Helm",
            "Running hybrid Kubernetes compute networks"
        ],
        "related_services": [
            "ECR",
            "VPC",
            "IAM Identity Center"
        ]
    },
    {
        "id": 268,
        "name": "ECR",
        "full_name": "Amazon Elastic Container Registry",
        "category": "Containers",
        "difficulty": "beginner",
        "description": "Amazon Elastic Container Registry stores and manages container image files.",
        "use_cases": [
            "Storing docker build output files",
            "Scanning container images for security bugs",
            "Distributing software images across regions"
        ],
        "related_services": [
            "ECS",
            "EKS",
            "CodeBuild"
        ]
    },
    {
        "id": 269,
        "name": "Fargate (Containers)",
        "full_name": "AWS Fargate for Containers",
        "category": "Containers",
        "difficulty": "intermediate",
        "description": "AWS Fargate for Containers deploys task containers without host management.",
        "use_cases": [
            "Running stateless microservice container units",
            "Executing scheduled backend job containers",
            "Scaling web apps serverless"
        ],
        "related_services": [
            "ECS",
            "EKS",
            "ECR"
        ]
    },
    {
        "id": 270,
        "name": "App Runner (Containers)",
        "full_name": "AWS App Runner Containers",
        "category": "Containers",
        "difficulty": "beginner",
        "description": "AWS App Runner Containers deploys container packages directly from code.",
        "use_cases": [
            "Deploying node web APIs from images",
            "Hosting static frontend containers easily",
            "Managing continuous container deployment flows"
        ],
        "related_services": [
            "ECR",
            "VPC",
            "RDS"
        ]
    },
    {
        "id": 271,
        "name": "Copilot CLI",
        "full_name": "AWS Copilot CLI",
        "category": "Containers",
        "difficulty": "beginner",
        "description": "AWS Copilot CLI builds, releases, and operates container apps on ECS.",
        "use_cases": [
            "Launching container clusters from local shells",
            "Setting up load balanced APIs easily",
            "Configuring dev staging setups dynamically"
        ],
        "related_services": [
            "ECS",
            "Fargate",
            "ECR"
        ]
    },
    {
        "id": 272,
        "name": "ECS Anywhere",
        "full_name": "Amazon ECS Anywhere",
        "category": "Containers",
        "difficulty": "advanced",
        "description": "Amazon ECS Anywhere runs ECS container tasks on local hardware.",
        "use_cases": [
            "Managing containers in local server rooms",
            "Standardizing container orchestration globally",
            "Processing local files before cloud sync"
        ],
        "related_services": [
            "ECS",
            "VPC",
            "Direct Connect"
        ]
    },
    {
        "id": 273,
        "name": "EKS Anywhere",
        "full_name": "Amazon EKS Anywhere",
        "category": "Containers",
        "difficulty": "advanced",
        "description": "Amazon EKS Anywhere runs Kubernetes clusters on your own infrastructure.",
        "use_cases": [
            "Hosting local Kubernetes apps on VMware",
            "Simplifying hybrid Kubernetes setups",
            "Operating clusters offline in remote areas"
        ],
        "related_services": [
            "EKS",
            "VPC",
            "Bottlerocket"
        ]
    },
    {
        "id": 274,
        "name": "EKS Distro",
        "full_name": "Amazon EKS Distro",
        "category": "Containers",
        "difficulty": "advanced",
        "description": "Amazon EKS Distro provides the same open-source Kubernetes used by EKS.",
        "use_cases": [
            "Building custom local Kubernetes images",
            "Enforcing uniform Kubernetes versions globally",
            "Running stable open-source container clusters"
        ],
        "related_services": [
            "EKS",
            "Bottlerocket",
            "EC2"
        ]
    },
    {
        "id": 275,
        "name": "EKS Blueprints",
        "full_name": "Amazon EKS Blueprints",
        "category": "Containers",
        "difficulty": "advanced",
        "description": "Amazon EKS Blueprints configure complete Kubernetes clusters with patterns.",
        "use_cases": [
            "Bootstraping clusters with monitoring tools",
            "Standardizing IAM rules on clusters",
            "Deploying developer setups with templates"
        ],
        "related_services": [
            "EKS",
            "CDK",
            "IAM"
        ]
    },
    {
        "id": 276,
        "name": "ROSA",
        "full_name": "Red Hat OpenShift on AWS",
        "category": "Containers",
        "difficulty": "advanced",
        "description": "Red Hat OpenShift on AWS runs managed OpenShift container setups.",
        "use_cases": [
            "Migrating enterprise OpenShift apps to AWS",
            "Integrating cloud services with RedHat tools",
            "Managing hybrid container workloads centrally"
        ],
        "related_services": [
            "EC2",
            "VPC",
            "IAM"
        ]
    },
    {
        "id": 277,
        "name": "Bottlerocket",
        "full_name": "Bottlerocket OS",
        "category": "Containers",
        "difficulty": "advanced",
        "description": "Bottlerocket is a Linux-based open-source operating system for containers.",
        "use_cases": [
            "Securing host nodes in Kubernetes pools",
            "Reducing operating system load on servers",
            "Automating host OS patch updates"
        ],
        "related_services": [
            "EKS",
            "ECS",
            "EC2"
        ]
    },
    {
        "id": 278,
        "name": "ECS Service Connect",
        "full_name": "Amazon ECS Service Connect",
        "category": "Containers",
        "difficulty": "intermediate",
        "description": "Amazon ECS Service Connect configures service-to-service communication.",
        "use_cases": [
            "Resolving container endpoints using names",
            "Routing microservice network traffic smoothly",
            "Collecting latency stats between containers"
        ],
        "related_services": [
            "ECS",
            "Cloud Map",
            "App Mesh"
        ]
    },
    {
        "id": 279,
        "name": "ECS Task Definitions",
        "full_name": "Amazon ECS Task Definitions",
        "category": "Containers",
        "difficulty": "beginner",
        "description": "Amazon ECS Task Definitions define docker properties for running containers.",
        "use_cases": [
            "Configuring memory limits for containers",
            "Binding storage volumes to docker pods",
            "Setting environment variables on nodes"
        ],
        "related_services": [
            "ECS",
            "ECR",
            "IAM"
        ]
    },
    {
        "id": 280,
        "name": "EKS Pod Identity",
        "full_name": "Amazon EKS Pod Identity",
        "category": "Containers",
        "difficulty": "intermediate",
        "description": "Amazon EKS Pod Identity links IAM roles to Kubernetes pods.",
        "use_cases": [
            "Authorizing pods to read S3 buckets",
            "Restricting database access to specific microservices",
            "Managing container credentials via IAM"
        ],
        "related_services": [
            "EKS",
            "IAM",
            "KMS"
        ]
    },
    {
        "id": 281,
        "name": "EKS Managed Node Groups",
        "full_name": "Amazon EKS Managed Node Groups",
        "category": "Containers",
        "difficulty": "intermediate",
        "description": "Amazon EKS Managed Node Groups automate provisioning of Kubernetes instances.",
        "use_cases": [
            "Scaling server instances in EKS clusters",
            "Automating host node drain procedures",
            "Updating cluster operating systems easily"
        ],
        "related_services": [
            "EKS",
            "EC2",
            "Auto Scaling"
        ]
    },
    {
        "id": 282,
        "name": "EKS Fargate Profile",
        "full_name": "Amazon EKS Fargate Profile",
        "category": "Containers",
        "difficulty": "intermediate",
        "description": "Amazon EKS Fargate Profile runs Kubernetes pods on serverless compute.",
        "use_cases": [
            "Eliminating host servers from EKS setups",
            "Running stateless web pods serverless",
            "Paying per-second for active container pods"
        ],
        "related_services": [
            "EKS",
            "Fargate",
            "ECR"
        ]
    },
    {
        "id": 283,
        "name": "ECS Capacity Providers",
        "full_name": "Amazon ECS Capacity Providers",
        "category": "Containers",
        "difficulty": "intermediate",
        "description": "Amazon ECS Capacity Providers manage compute scaling for container tasks.",
        "use_cases": [
            "Auto-scaling EC2 instances for ECS tasks",
            "Using Fargate Spot dynamically for load",
            "Optimizing compute resource availability"
        ],
        "related_services": [
            "ECS",
            "EC2",
            "Auto Scaling"
        ]
    },
    {
        "id": 284,
        "name": "App Mesh (Containers)",
        "full_name": "AWS App Mesh Containers",
        "category": "Containers",
        "difficulty": "advanced",
        "description": "AWS App Mesh Containers manages network routes for container services.",
        "use_cases": [
            "Setting up canary deployments for containers",
            "Encrypting traffic between docker nodes",
            "Tracking container request paths visually"
        ],
        "related_services": [
            "App Mesh",
            "ECS",
            "EKS"
        ]
    },
    {
        "id": 285,
        "name": "Cloud Map (Containers)",
        "full_name": "AWS Cloud Map Containers",
        "category": "Containers",
        "difficulty": "intermediate",
        "description": "AWS Cloud Map Containers resolves dynamic network locations of containers.",
        "use_cases": [
            "Mapping container instances to domain endpoints",
            "Configuring health checks for microservices",
            "Simplifying internal container API calls"
        ],
        "related_services": [
            "Cloud Map",
            "ECS",
            "EKS"
        ]
    },
    {
        "id": 286,
        "name": "IoT Core",
        "full_name": "AWS IoT Core",
        "category": "IoT",
        "difficulty": "beginner",
        "description": "AWS IoT Core connects devices to AWS services securely.",
        "use_cases": [
            "Connecting smart home devices to cloud backends",
            "Processing telemetry data from truck fleets",
            "Managing secure device identity records"
        ],
        "related_services": [
            "IoT Greengrass",
            "Lambda",
            "DynamoDB"
        ]
    },
    {
        "id": 287,
        "name": "IoT Greengrass",
        "full_name": "AWS IoT Greengrass",
        "category": "IoT",
        "difficulty": "intermediate",
        "description": "AWS IoT Greengrass runs local compute and data caching on devices.",
        "use_cases": [
            "Executing Python code on factory machines",
            "Filtering device telemetry before uploads",
            "Running offline controller scripts"
        ],
        "related_services": [
            "IoT Core",
            "Lambda",
            "S3"
        ]
    },
    {
        "id": 288,
        "name": "IoT Analytics",
        "full_name": "AWS IoT Analytics",
        "category": "IoT",
        "difficulty": "intermediate",
        "description": "AWS IoT Analytics runs analytics on massive telemetry datasets.",
        "use_cases": [
            "Cleaning device messages before analysis",
            "Analyzing historical device battery trends",
            "Predicting device connectivity failures"
        ],
        "related_services": [
            "IoT Core",
            "S3",
            "QuickSight"
        ]
    },
    {
        "id": 289,
        "name": "IoT Events",
        "full_name": "AWS IoT Events",
        "category": "IoT",
        "difficulty": "advanced",
        "description": "AWS IoT Events detects and responds to events from IoT sensors.",
        "use_cases": [
            "Triggering alerts when machines overheat",
            "Detecting water leaks in pipeline systems",
            "Opening circuit breakers on current spikes"
        ],
        "related_services": [
            "IoT Core",
            "Lambda",
            "SNS"
        ]
    },
    {
        "id": 290,
        "name": "IoT SiteWise",
        "full_name": "AWS IoT SiteWise",
        "category": "IoT",
        "difficulty": "advanced",
        "description": "AWS IoT SiteWise collects, structures, and searches industrial facility data.",
        "use_cases": [
            "Tracking manufacturing line output performance",
            "Structuring sensor readings from wind farms",
            "Building dashboards for plant managers"
        ],
        "related_services": [
            "IoT Core",
            "IoT TwinMaker",
            "S3"
        ]
    },
    {
        "id": 291,
        "name": "IoT TwinMaker",
        "full_name": "AWS IoT TwinMaker",
        "category": "IoT",
        "difficulty": "advanced",
        "description": "AWS IoT TwinMaker builds digital twins of physical systems.",
        "use_cases": [
            "Modeling building temperature zones visually",
            "Simulating factory layouts in 3D graphs",
            "Overlaying live sensor data on equipment models"
        ],
        "related_services": [
            "IoT SiteWise",
            "S3",
            "Managed Grafana"
        ]
    },
    {
        "id": 292,
        "name": "IoT FleetWise",
        "full_name": "AWS IoT FleetWise",
        "category": "IoT",
        "difficulty": "advanced",
        "description": "AWS IoT FleetWise collects and transfers vehicle data to clouds.",
        "use_cases": [
            "Ingesting engine data from test car fleets",
            "Standardizing vehicle signals across brands",
            "Filtering dashcam footage on event events"
        ],
        "related_services": [
            "IoT Core",
            "S3",
            "Timestream"
        ]
    },
    {
        "id": 293,
        "name": "IoT Device Defender",
        "full_name": "AWS IoT Device Defender",
        "category": "IoT",
        "difficulty": "intermediate",
        "description": "AWS IoT Device Defender audits and monitors security settings of devices.",
        "use_cases": [
            "Flagging devices sending high traffic volume",
            "Auditing device certificate expiration rules",
            "Alerting on anomalous connections to nodes"
        ],
        "related_services": [
            "IoT Core",
            "Security Hub",
            "SNS"
        ]
    },
    {
        "id": 294,
        "name": "IoT Device Management",
        "full_name": "AWS IoT Device Management",
        "category": "IoT",
        "difficulty": "intermediate",
        "description": "AWS IoT Device Management registers, organizes, and monitors device fleets.",
        "use_cases": [
            "Pushing firmware patches to device clusters",
            "Grouping devices by physical location tags",
            "Querying status records of dynamic devices"
        ],
        "related_services": [
            "IoT Core",
            "S3",
            "CloudWatch"
        ]
    },
    {
        "id": 295,
        "name": "FreeRTOS",
        "full_name": "FreeRTOS",
        "category": "IoT",
        "difficulty": "intermediate",
        "description": "FreeRTOS is a real-time operating system for microcontrollers.",
        "use_cases": [
            "Running micro-controllers on smart appliances",
            "Securing micro-controller connections to AWS",
            "Scheduling tasks on local micro-chips"
        ],
        "related_services": [
            "IoT Core",
            "IoT Greengrass",
            "KMS"
        ]
    },
    {
        "id": 296,
        "name": "IoT ExpressLink",
        "full_name": "AWS IoT ExpressLink",
        "category": "IoT",
        "difficulty": "beginner",
        "description": "AWS IoT ExpressLink provides secure cloud connectivity hardware modules.",
        "use_cases": [
            "Adding wifi access to simple sensors",
            "Offloading encryption tasks from chips",
            "Accelerating prototype device builds"
        ],
        "related_services": [
            "IoT Core",
            "KMS",
            "IAM"
        ]
    },
    {
        "id": 297,
        "name": "IoT RoboRunner",
        "full_name": "AWS IoT RoboRunner",
        "category": "IoT",
        "difficulty": "advanced",
        "description": "AWS IoT RoboRunner orchestrates fleets of autonomous mobile robots.",
        "use_cases": [
            "Coordinating robot pathways in warehouses",
            "Standardizing robot status formats centrally",
            "Managing tasks across forklift brands"
        ],
        "related_services": [
            "IoT Core",
            "Lambda",
            "DynamoDB"
        ]
    },
    {
        "id": 298,
        "name": "IoT 1-Click",
        "full_name": "AWS IoT 1-Click",
        "category": "IoT",
        "difficulty": "beginner",
        "description": "AWS IoT 1-Click triggers simple Lambda functions from simple devices.",
        "use_cases": [
            "Reordering office supplies via buttons",
            "Triggering help requests from desk buttons",
            "Opening garage gates using key fobs"
        ],
        "related_services": [
            "Lambda",
            "IoT Core",
            "SNS"
        ]
    },
    {
        "id": 299,
        "name": "Sidewalk",
        "full_name": "AWS Amazon Sidewalk",
        "category": "IoT",
        "difficulty": "beginner",
        "description": "AWS Amazon Sidewalk is a shared network that helps devices work better.",
        "use_cases": [
            "Connecting pet trackers outside home ranges",
            "Receiving mailbox sensor alerts remotely",
            "Provisioning outdoor weather monitors easily"
        ],
        "related_services": [
            "IoT Core",
            "KMS",
            "IAM"
        ]
    },
    {
        "id": 300,
        "name": "IoT Device SDK",
        "full_name": "AWS IoT Device SDK",
        "category": "IoT",
        "difficulty": "beginner",
        "description": "AWS IoT Device SDK contains libraries to connect devices to AWS.",
        "use_cases": [
            "Connecting Raspberry Pi scripts to IoT Core",
            "Publishing JSON telemetry from microcontrollers",
            "Authenticating devices using private certificates"
        ],
        "related_services": [
            "IoT Core",
            "IAM",
            "KMS"
        ]
    },
    {
        "id": 301,
        "name": "IoT Device Tester",
        "full_name": "AWS IoT Device Tester",
        "category": "IoT",
        "difficulty": "advanced",
        "description": "AWS IoT Device Tester verifies if devices work with AWS IoT.",
        "use_cases": [
            "Testing custom hardware board integrations",
            "Validating RTOS configurations on boards",
            "Filing compliance reports for hardware"
        ],
        "related_services": [
            "FreeRTOS",
            "IoT Greengrass",
            "S3"
        ]
    },
    {
        "id": 302,
        "name": "IoT Core for LoRaWAN",
        "full_name": "AWS IoT Core for LoRaWAN",
        "category": "IoT",
        "difficulty": "intermediate",
        "description": "AWS IoT Core for LoRaWAN connects long-range wireless devices.",
        "use_cases": [
            "Connecting soil moisture sensors across farms",
            "Monitoring utility meters in city subnets",
            "Managing private LoRaWAN gateways centrally"
        ],
        "related_services": [
            "IoT Core",
            "VPC",
            "Lambda"
        ]
    },
    {
        "id": 303,
        "name": "IoT Secure Tunneling",
        "full_name": "AWS IoT Secure Tunneling",
        "category": "IoT",
        "difficulty": "intermediate",
        "description": "AWS IoT Secure Tunneling creates secure tunnels to remote devices.",
        "use_cases": [
            "Accessing device configuration portals remotely",
            "Debugging offline sensors behind firewalls",
            "Running secure terminal commands on edge nodes"
        ],
        "related_services": [
            "IoT Core",
            "IAM",
            "KMS"
        ]
    },
    {
        "id": 304,
        "name": "IoT TwinMaker Scene Viewer",
        "full_name": "AWS IoT TwinMaker Scene Viewer",
        "category": "IoT",
        "difficulty": "advanced",
        "description": "AWS IoT TwinMaker Scene Viewer displays 3D digital twin models.",
        "use_cases": [
            "Embedding 3D facility models in dashboards",
            "Visualizing temperature heatmaps on plant layouts",
            "Interacting with active machine overlays"
        ],
        "related_services": [
            "IoT TwinMaker",
            "Managed Grafana",
            "S3"
        ]
    },
    {
        "id": 305,
        "name": "IoT Analytics Datastore",
        "full_name": "AWS IoT Analytics Datastore",
        "category": "IoT",
        "difficulty": "intermediate",
        "description": "AWS IoT Analytics Datastore stores processed message data files.",
        "use_cases": [
            "Retaining clean sensor logs for years",
            "Serving structured datasets to SQL queries",
            "Archiving device logs before dashboard runs"
        ],
        "related_services": [
            "IoT Analytics",
            "S3",
            "QuickSight"
        ]
    },
    {
        "id": 306,
        "name": "Migration Hub",
        "full_name": "AWS Migration Hub",
        "category": "Migration",
        "difficulty": "beginner",
        "description": "AWS Migration Hub tracks progress of application migrations in one place.",
        "use_cases": [
            "Monitoring server discovery inventories",
            "Tracking migration status across target systems",
            "Viewing system dependency diagrams centrally"
        ],
        "related_services": [
            "Discovery Service",
            "MGN",
            "DMS"
        ]
    },
    {
        "id": 307,
        "name": "DMS",
        "full_name": "AWS Database Migration Service Migration",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS Database Migration Service Migration runs live migrations of database stores.",
        "use_cases": [
            "Migrating SQL Server databases to Aurora",
            "Replicating local transactional tables to AWS",
            "Reducing database downtime during cutoff hours"
        ],
        "related_services": [
            "RDS",
            "Schema Conversion Tool",
            "VPC"
        ]
    },
    {
        "id": 308,
        "name": "SMS",
        "full_name": "AWS Server Migration Service",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS Server Migration Service automates migration of virtual machine fleets.",
        "use_cases": [
            "Replicating VMware images to AMI formats",
            "Scheduling server migrations in batches",
            "Reducing local hypervisor server loads"
        ],
        "related_services": [
            "EC2",
            "VPC",
            "IAM"
        ]
    },
    {
        "id": 309,
        "name": "DataSync (Migration)",
        "full_name": "AWS DataSync Migration",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS DataSync Migration moves large active datasets to AWS storage.",
        "use_cases": [
            "Migrating local network storage to S3",
            "Syncing active file systems before migration cutoffs",
            "Transferring large asset directories securely"
        ],
        "related_services": [
            "S3",
            "EFS",
            "Direct Connect"
        ]
    },
    {
        "id": 310,
        "name": "Snow Family (Migration)",
        "full_name": "AWS Snow Family Migration",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS Snow Family Migration transfers petabytes of local files offline.",
        "use_cases": [
            "Shipping datacenter backup files to AWS",
            "Moving large database files physically",
            "Migrating assets from slow network zones"
        ],
        "related_services": [
            "S3",
            "KMS",
            "IAM"
        ]
    },
    {
        "id": 311,
        "name": "Application Discovery Service",
        "full_name": "AWS Application Discovery Service",
        "category": "Migration",
        "difficulty": "advanced",
        "description": "AWS Application Discovery Service collects server configurations to plan migrations.",
        "use_cases": [
            "Scanning local VMware virtual machines",
            "Mapping server communication network flows",
            "Estimating AWS hosting costs based on profiles"
        ],
        "related_services": [
            "Migration Hub",
            "EC2",
            "Config"
        ]
    },
    {
        "id": 312,
        "name": "Application Migration Service",
        "full_name": "AWS Application Migration Service",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS Application Migration Service migrates physical and virtual servers to AWS.",
        "use_cases": [
            "Replicating server drives in real-time",
            "Launching cloned EC2 test instances",
            "Automating server conversion to AWS formats"
        ],
        "related_services": [
            "EC2",
            "VPC",
            "IAM"
        ]
    },
    {
        "id": 313,
        "name": "Mainframe Modernization",
        "full_name": "AWS Mainframe Modernization",
        "category": "Migration",
        "difficulty": "advanced",
        "description": "AWS Mainframe Modernization replatforms and refactors legacy mainframe workloads.",
        "use_cases": [
            "Converting legacy COBOL to Java systems",
            "Migrating DB2 data to PostgreSQL tables",
            "Testing mainframe logic on AWS clusters"
        ],
        "related_services": [
            "ECS",
            "App Runner",
            "RDS"
        ]
    },
    {
        "id": 314,
        "name": "Migration Evaluator",
        "full_name": "AWS Migration Evaluator",
        "category": "Migration",
        "difficulty": "beginner",
        "description": "AWS Migration Evaluator builds data-driven business cases for AWS migration.",
        "use_cases": [
            "Analyzing server resource utilization rates",
            "Estimating license savings on AWS",
            "Presenting cost charts to business leaders"
        ],
        "related_services": [
            "Migration Hub",
            "EC2",
            "Organizations"
        ]
    },
    {
        "id": 315,
        "name": "Transfer Family (Migration)",
        "full_name": "AWS Transfer Family Migration",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS Transfer Family Migration ingests files securely from external vendors.",
        "use_cases": [
            "Migrating legacy SFTP portals to AWS",
            "Writing incoming files directly to S3",
            "Simplifying file transfer client access rules"
        ],
        "related_services": [
            "S3",
            "VPC",
            "Route 53"
        ]
    },
    {
        "id": 316,
        "name": "Schema Conversion Tool (Migration)",
        "full_name": "AWS Schema Conversion Tool Migration",
        "category": "Migration",
        "difficulty": "advanced",
        "description": "AWS Schema Conversion Tool Migration converts database schemas between engines.",
        "use_cases": [
            "Generating database code conversion reports",
            "Translating Oracle PL/SQL to PgSQL scripts",
            "Mapping database tables to RDS schemas"
        ],
        "related_services": [
            "DMS",
            "RDS",
            "Redshift"
        ]
    },
    {
        "id": 317,
        "name": "CloudEndure Migration",
        "full_name": "AWS CloudEndure Migration",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS CloudEndure Migration replicates server drives live for legacy operating systems.",
        "use_cases": [
            "Migrating older Linux server versions",
            "Running continuous block replication checks",
            "Failing over workloads during migrations"
        ],
        "related_services": [
            "EC2",
            "VPC",
            "IAM"
        ]
    },
    {
        "id": 318,
        "name": "VM Import/Export",
        "full_name": "AWS VM Import/Export",
        "category": "Migration",
        "difficulty": "advanced",
        "description": "AWS VM Import/Export imports virtual machine images into EC2 instances.",
        "use_cases": [
            "Converting VMDK files to AWS AMIs",
            "Exporting EC2 images to local hypervisors",
            "Integrating local builds with AMI libraries"
        ],
        "related_services": [
            "EC2",
            "S3",
            "IAM"
        ]
    },
    {
        "id": 319,
        "name": "EMP",
        "full_name": "AWS End-of-Support Migration Program",
        "category": "Migration",
        "difficulty": "advanced",
        "description": "AWS End-of-Support Migration Program packages legacy Windows Server applications.",
        "use_cases": [
            "Migrating old ASP.NET apps to AWS",
            "Decoupling server apps from old OS libraries",
            "Running legacy software on newer servers"
        ],
        "related_services": [
            "EC2",
            "Systems Manager",
            "IAM"
        ]
    },
    {
        "id": 320,
        "name": "Refactor Spaces",
        "full_name": "AWS Migration Hub Refactor Spaces",
        "category": "Migration",
        "difficulty": "advanced",
        "description": "AWS Migration Hub Refactor Spaces simplifies building microservice gateways.",
        "use_cases": [
            "Routing traffic from legacy apps to microservices",
            "Managing multi-account network bridges easily",
            "Implementing strangler-fig pattern routes"
        ],
        "related_services": [
            "Transit Gateway",
            "VPC",
            "API Gateway"
        ]
    },
    {
        "id": 321,
        "name": "Orchestrator",
        "full_name": "AWS Migration Hub Orchestrator",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS Migration Hub Orchestrator automates step-by-step migration project plans.",
        "use_cases": [
            "Automating standard SAP system migrations",
            "Executing sequential server launch steps",
            "Reducing human errors in migrations"
        ],
        "related_services": [
            "Migration Hub",
            "EC2",
            "Systems Manager"
        ]
    },
    {
        "id": 322,
        "name": "Strategy Recommendations",
        "full_name": "AWS Migration Hub Strategy Recommendations",
        "category": "Migration",
        "difficulty": "advanced",
        "description": "AWS Migration Hub Strategy Recommendations analyzes codebases to recommend migration paths.",
        "use_cases": [
            "Scanning source repositories for cloud compatibility",
            "Checking database configurations for upgrade paths",
            "Recommending serverless refactoring targets"
        ],
        "related_services": [
            "Migration Hub",
            "CodeCommit",
            "RDS"
        ]
    },
    {
        "id": 323,
        "name": "AWS Wickr",
        "full_name": "AWS Wickr",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS Wickr provides secure communication channels for migration teams.",
        "use_cases": [
            "Sharing system passwords during cutoff hours",
            "Coordinating emergency team calls securely",
            "Exchanging file credentials with compliance rules"
        ],
        "related_services": [
            "IAM",
            "KMS",
            "S3"
        ]
    },
    {
        "id": 324,
        "name": "Well-Architected Tool (Migration)",
        "full_name": "AWS Well-Architected Tool Migration",
        "category": "Migration",
        "difficulty": "beginner",
        "description": "AWS Well-Architected Tool Migration reviews workloads against migration best practices.",
        "use_cases": [
            "Checking migration design checklists centrally",
            "Identifying technical debt in designs",
            "Filing optimization plans to architecture boards"
        ],
        "related_services": [
            "Well-Architected Tool",
            "Organizations",
            "Config"
        ]
    },
    {
        "id": 325,
        "name": "Database Migration Service Serverless",
        "full_name": "AWS DMS Serverless",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS DMS Serverless provisions migration resources dynamically based on load.",
        "use_cases": [
            "Migrating database clusters without sizing instances",
            "Handling spikes in replication data queues",
            "Optimizing data migration budgets"
        ],
        "related_services": [
            "DMS",
            "RDS",
            "VPC"
        ]
    },
    {
        "id": 326,
        "name": "Migration Hub Refactor Spaces Environment",
        "full_name": "AWS Refactor Spaces Environment",
        "category": "Migration",
        "difficulty": "advanced",
        "description": "AWS Refactor Spaces Environment sets up isolated multi-account network bridges.",
        "use_cases": [
            "Isolating legacy and new app accounts",
            "Bridging subnets across organization units",
            "Enforcing central routing access rules"
        ],
        "related_services": [
            "Refactor Spaces",
            "VPC",
            "Transit Gateway"
        ]
    },
    {
        "id": 327,
        "name": "Application Migration Service Agent",
        "full_name": "AWS MGN Replication Agent",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS MGN Replication Agent replicates local disk writes to AWS target areas.",
        "use_cases": [
            "Replicating database drives continuously",
            "Encrypting replication traffic on local nodes",
            "Monitoring replication synchronization logs"
        ],
        "related_services": [
            "Application Migration Service",
            "EC2",
            "KMS"
        ]
    },
    {
        "id": 328,
        "name": "MGN Replication Servers",
        "full_name": "AWS MGN Replication Servers",
        "category": "Migration",
        "difficulty": "advanced",
        "description": "AWS MGN Replication Servers coordinate incoming disk write blocks.",
        "use_cases": [
            "Managing temporary staging storage areas",
            "Scaling replication receivers automatically",
            "Ensuring data integrity in transit"
        ],
        "related_services": [
            "Application Migration Service",
            "EC2",
            "EBS"
        ]
    },
    {
        "id": 329,
        "name": "Migration Evaluator Agentless Collector",
        "full_name": "AWS Migration Evaluator Collector",
        "category": "Migration",
        "difficulty": "advanced",
        "description": "AWS Migration Evaluator Collector gathers local server metrics without host agents.",
        "use_cases": [
            "Collecting VMware hypervisor performance logs",
            "Analyzing local memory allocation trends",
            "Auditing network interfaces passively"
        ],
        "related_services": [
            "Migration Evaluator",
            "Migration Hub",
            "VPC"
        ]
    },
    {
        "id": 330,
        "name": "Snowball Edge Storage Optimized",
        "full_name": "AWS Snowball Edge Storage Optimized",
        "category": "Migration",
        "difficulty": "intermediate",
        "description": "AWS Snowball Edge Storage Optimized provides high-speed local data loading.",
        "use_cases": [
            "Transferring hundreds of local terabytes physically",
            "Storing database dump archives securely",
            "Collecting data from survey stations"
        ],
        "related_services": [
            "Snowball",
            "S3",
            "KMS"
        ]
    },
    {
        "id": 331,
        "name": "Cost Explorer",
        "full_name": "AWS Cost Explorer",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Cost Explorer visualizes and analyzes your AWS spend over time.",
        "use_cases": [
            "Tracking monthly EC2 spending trends",
            "Forecasting infrastructure costs for quarters",
            "Identifying cost spikes on dashboards"
        ],
        "related_services": [
            "Budgets",
            "Organizations",
            "Anomaly Detection"
        ]
    },
    {
        "id": 332,
        "name": "AWS Budgets",
        "full_name": "AWS Budgets",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Budgets sets custom budgets that alert you when costs exceed limits.",
        "use_cases": [
            "Alerting teams when bills hit limits",
            "Tracking daily compute credit usage",
            "Triggering actions to stop test systems"
        ],
        "related_services": [
            "Cost Explorer",
            "SNS",
            "Chatbot"
        ]
    },
    {
        "id": 333,
        "name": "Savings Plans (Cost)",
        "full_name": "AWS Savings Plans Cost",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Savings Plans Cost offers lower rates in exchange for commitments.",
        "use_cases": [
            "Purchasing compute savings plans centrally",
            "Auditing monthly savings plan coverage",
            "Optimizing organization billing rates"
        ],
        "related_services": [
            "Savings Plans",
            "EC2",
            "Lambda"
        ]
    },
    {
        "id": 334,
        "name": "Trusted Advisor (Cost)",
        "full_name": "AWS Trusted Advisor Cost",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Trusted Advisor Cost highlights idle resources to save money.",
        "use_cases": [
            "Identifying unattached EBS storage volumes",
            "Flagging low-utilization EC2 instances",
            "Reviewing idle load balancer allocations"
        ],
        "related_services": [
            "Trusted Advisor",
            "EC2",
            "EBS"
        ]
    },
    {
        "id": 335,
        "name": "Compute Optimizer",
        "full_name": "AWS Compute Optimizer",
        "category": "Cost Management",
        "difficulty": "intermediate",
        "description": "AWS Compute Optimizer recommends optimal AWS resources for your workloads.",
        "use_cases": [
            "Sizing server instances based on usage",
            "Finding over-provisioned ECS task limits",
            "Recommending EBS volume performance tweaks"
        ],
        "related_services": [
            "EC2",
            "CloudWatch",
            "Auto Scaling"
        ]
    },
    {
        "id": 336,
        "name": "Cost and Usage Report",
        "full_name": "AWS Cost and Usage Report",
        "category": "Cost Management",
        "difficulty": "intermediate",
        "description": "AWS Cost and Usage Report delivers detailed billing line-items to S3.",
        "use_cases": [
            "Aggregating raw billing logs for analysis",
            "Analyzing per-resource pricing breakdowns",
            "Feeding billing data to database warehouses"
        ],
        "related_services": [
            "S3",
            "Athena",
            "Redshift"
        ]
    },
    {
        "id": 337,
        "name": "Billing Console",
        "full_name": "AWS Billing Console",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Billing Console manages payment settings and invoices centrally.",
        "use_cases": [
            "Paying monthly account invoice bills",
            "Configuring tax registration parameters",
            "Viewing billing credit balances"
        ],
        "related_services": [
            "Organizations",
            "Cost Explorer",
            "Budgets"
        ]
    },
    {
        "id": 338,
        "name": "Free Tier",
        "full_name": "AWS Free Tier",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Free Tier provides free usage limits for specific services.",
        "use_cases": [
            "Testing Lambda functions for free",
            "Hosting free trial EC2 instances",
            "Storing small test files on S3"
        ],
        "related_services": [
            "EC2",
            "Lambda",
            "S3"
        ]
    },
    {
        "id": 339,
        "name": "Reserved Instance Marketplace",
        "full_name": "Reserved Instance Marketplace",
        "category": "Cost Management",
        "difficulty": "intermediate",
        "description": "Reserved Instance Marketplace sells unused Amazon EC2 Reserved Instances.",
        "use_cases": [
            "Selling unwanted reservation contracts online",
            "Buying short-term discounted instances",
            "Optimizing contract commitment durations"
        ],
        "related_services": [
            "EC2",
            "Billing Console",
            "Reserved Instances"
        ]
    },
    {
        "id": 340,
        "name": "Spot Instance Advisor",
        "full_name": "Amazon EC2 Spot Instance Advisor",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "Amazon EC2 Spot Instance Advisor finds regions with lowest spot interruption rates.",
        "use_cases": [
            "Estimating spot savings rates by class",
            "Checking pool availability parameters",
            "Planning backup worker fleet regions"
        ],
        "related_services": [
            "EC2",
            "Spot Instances",
            "Auto Scaling"
        ]
    },
    {
        "id": 341,
        "name": "Purchase Order Management",
        "full_name": "AWS Purchase Order Management",
        "category": "Cost Management",
        "difficulty": "intermediate",
        "description": "AWS Purchase Order Management manages business purchase orders in billing.",
        "use_cases": [
            "Linking purchase orders to invoices",
            "Configuring PO expiration alert emails",
            "Tracking billing status across departments"
        ],
        "related_services": [
            "Billing Console",
            "Organizations",
            "Budgets"
        ]
    },
    {
        "id": 342,
        "name": "Pricing Calculator",
        "full_name": "AWS Pricing Calculator",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Pricing Calculator estimates costs for new cloud architectures.",
        "use_cases": [
            "Estimating costs before launching projects",
            "Comparing pricing options for databases",
            "Modeling database growth cost curves"
        ],
        "related_services": [
            "EC2",
            "RDS",
            "S3"
        ]
    },
    {
        "id": 343,
        "name": "Cost Anomaly Detection",
        "full_name": "AWS Cost Anomaly Detection",
        "category": "Cost Management",
        "difficulty": "intermediate",
        "description": "AWS Cost Anomaly Detection uses machine learning to find unexpected costs.",
        "use_cases": [
            "Detecting cost spikes in real-time",
            "Identifying responsible resources for bills",
            "Sending anomaly reports to slack channels"
        ],
        "related_services": [
            "Cost Explorer",
            "SNS",
            "Budgets"
        ]
    },
    {
        "id": 344,
        "name": "Carbon Footprint Tool",
        "full_name": "AWS Customer Carbon Footprint Tool",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Customer Carbon Footprint Tool tracks carbon emissions from AWS usage.",
        "use_cases": [
            "Filing corporate sustainability audit reports",
            "Measuring carbon savings of cloud migration",
            "Tracking emission trends across regions"
        ],
        "related_services": [
            "Billing Console",
            "Organizations",
            "QuickSight"
        ]
    },
    {
        "id": 345,
        "name": "Billing Conductor",
        "full_name": "AWS Billing Conductor",
        "category": "Cost Management",
        "difficulty": "advanced",
        "description": "AWS Billing Conductor customizes billing data for chargebacks.",
        "use_cases": [
            "Applying custom rates to partner accounts",
            "Generating custom invoices for clients",
            "Grouping billing data by business units"
        ],
        "related_services": [
            "Billing Console",
            "Organizations",
            "Cost Explorer"
        ]
    },
    {
        "id": 346,
        "name": "Cost Allocation Tags",
        "full_name": "AWS Cost Allocation Tags",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Cost Allocation Tags track resource costs using custom tags.",
        "use_cases": [
            "Tracking project costs using label tags",
            "Filtering billing records by department",
            "Enforcing cost tags on resources"
        ],
        "related_services": [
            "Billing Console",
            "Cost Explorer",
            "Config"
        ]
    },
    {
        "id": 347,
        "name": "Consolidated Billing",
        "full_name": "AWS Consolidated Billing",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Consolidated Billing consolidates payments for multiple accounts.",
        "use_cases": [
            "Paying one invoice for all accounts",
            "Sharing tier volume discounts globally",
            "Simplifying organizational accounting steps"
        ],
        "related_services": [
            "Organizations",
            "Billing Console",
            "Cost Explorer"
        ]
    },
    {
        "id": 348,
        "name": "Budget Actions",
        "full_name": "AWS Budget Actions",
        "category": "Cost Management",
        "difficulty": "intermediate",
        "description": "AWS Budget Actions run automated steps when budgets breach limits.",
        "use_cases": [
            "Stopping test servers automatically on limit",
            "Attaching restrictive IAM policies to users",
            "Shutting down ECS tasks to save cost"
        ],
        "related_services": [
            "Budgets",
            "EC2",
            "IAM"
        ]
    },
    {
        "id": 349,
        "name": "Cost Categories",
        "full_name": "AWS Cost Categories",
        "category": "Cost Management",
        "difficulty": "intermediate",
        "description": "AWS Cost Categories group billing data using custom rules.",
        "use_cases": [
            "Grouping database and app costs by team",
            "Mapping variable tags to simple cost buckets",
            "Visualizing product line costs on charts"
        ],
        "related_services": [
            "Cost Explorer",
            "Billing Console",
            "Organizations"
        ]
    },
    {
        "id": 350,
        "name": "Billing Alarm (CloudWatch)",
        "full_name": "AWS Billing Alarm",
        "category": "Cost Management",
        "difficulty": "beginner",
        "description": "AWS Billing Alarm alerts you when estimated charges breach thresholds.",
        "use_cases": [
            "Sending emails when charges go up",
            "Monitoring database spend using simple metrics",
            "Failing safe on testing configurations"
        ],
        "related_services": [
            "CloudWatch",
            "SNS",
            "Billing Console"
        ]
    },
    {
        "id": 351,
        "name": "CloudWatch",
        "full_name": "Amazon CloudWatch",
        "category": "Management",
        "difficulty": "beginner",
        "description": "Amazon CloudWatch monitors resource metrics and system logs.",
        "use_cases": [
            "Tracking server CPU usage charts",
            "Triggering alerts on high server errors",
            "Building application health dashboards"
        ],
        "related_services": [
            "EC2",
            "SNS",
            "CloudTrail"
        ]
    },
    {
        "id": 352,
        "name": "CloudTrail",
        "full_name": "AWS CloudTrail",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS CloudTrail audits API calls and system activity.",
        "use_cases": [
            "Logging who launched a server instance",
            "Tracking parameter updates in systems",
            "Auditing security credential changes"
        ],
        "related_services": [
            "IAM",
            "S3",
            "KMS"
        ]
    },
    {
        "id": 353,
        "name": "AWS Config",
        "full_name": "AWS Config",
        "category": "Management",
        "difficulty": "intermediate",
        "description": "AWS Config assesses, audits, and evaluates resource configurations.",
        "use_cases": [
            "Tracking history of network adjustments",
            "Alerting on public database buckets",
            "Automating compliance check rules"
        ],
        "related_services": [
            "IAM",
            "S3",
            "Security Hub"
        ]
    },
    {
        "id": 354,
        "name": "Organizations",
        "full_name": "AWS Organizations",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS Organizations manages multiple AWS accounts from a central hub.",
        "use_cases": [
            "Creating new developer accounts easily",
            "Consolidating invoices for payment billing",
            "Enforcing security baselines across units"
        ],
        "related_services": [
            "IAM Identity Center",
            "Billing Console",
            "Config"
        ]
    },
    {
        "id": 355,
        "name": "Control Tower",
        "full_name": "AWS Control Tower",
        "category": "Management",
        "difficulty": "advanced",
        "description": "AWS Control Tower sets up and governs secure multi-account environments.",
        "use_cases": [
            "Configuring landing zone setups automatically",
            "Applying standard guardrails to accounts",
            "Enforcing central login authentication"
        ],
        "related_services": [
            "Organizations",
            "IAM Identity Center",
            "Config"
        ]
    },
    {
        "id": 356,
        "name": "Service Catalog (Management)",
        "full_name": "AWS Service Catalog Management",
        "category": "Management",
        "difficulty": "intermediate",
        "description": "AWS Service Catalog Management maintains approved application templates.",
        "use_cases": [
            "Publishing standard network designs centrally",
            "Controlling application versions in folders",
            "Auditing user deployments against rules"
        ],
        "related_services": [
            "Service Catalog",
            "CDK",
            "CloudFormation"
        ]
    },
    {
        "id": 357,
        "name": "AWS Health",
        "full_name": "AWS Health Dashboard",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS Health Dashboard alerts you to service degradations and updates.",
        "use_cases": [
            "Checking regional service outage statuses",
            "Tracking scheduled maintenance on instances",
            "Automating system alerts on updates"
        ],
        "related_services": [
            "EventBridge",
            "SNS",
            "CloudWatch"
        ]
    },
    {
        "id": 358,
        "name": "Personal Health Dashboard",
        "full_name": "AWS Personal Health Dashboard",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS Personal Health Dashboard displays service events affecting your resources.",
        "use_cases": [
            "Alerting on database instance reboot schedules",
            "Tracking account credential leaks warnings",
            "Monitoring API endpoint health issues"
        ],
        "related_services": [
            "AWS Health",
            "EventBridge",
            "SNS"
        ]
    },
    {
        "id": 359,
        "name": "Well-Architected Tool",
        "full_name": "AWS Well-Architected Tool",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS Well-Architected Tool reviews workloads against architectural standards.",
        "use_cases": [
            "Evaluating system setups using questionnaires",
            "Identifying critical security design flaws",
            "Tracking optimization goals across teams"
        ],
        "related_services": [
            "Organizations",
            "Config",
            "CloudTrail"
        ]
    },
    {
        "id": 360,
        "name": "Service Quotas",
        "full_name": "AWS Service Quotas",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS Service Quotas views and manages service limit increases.",
        "use_cases": [
            "Requesting higher server count limits",
            "Checking current limit utilization rates",
            "Alerting when limits approach limits"
        ],
        "related_services": [
            "CloudWatch",
            "Organizations",
            "Support Center"
        ]
    },
    {
        "id": 361,
        "name": "Resource Groups",
        "full_name": "AWS Resource Groups",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS Resource Groups organize resources based on custom tag rules.",
        "use_cases": [
            "Grouping resources by project tags",
            "Running actions on specific resource groups",
            "Tracking health status of environment blocks"
        ],
        "related_services": [
            "Systems Manager",
            "Tag Editor",
            "CloudWatch"
        ]
    },
    {
        "id": 362,
        "name": "Tag Editor",
        "full_name": "AWS Tag Editor",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS Tag Editor edits metadata tags on many resources at once.",
        "use_cases": [
            "Adding department tags to server fleets",
            "Standardizing cost tracking tag formats",
            "Cleaning up missing tags on systems"
        ],
        "related_services": [
            "Resource Groups",
            "Billing Console",
            "Config"
        ]
    },
    {
        "id": 363,
        "name": "Resource Explorer",
        "full_name": "AWS Resource Explorer",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS Resource Explorer searches for your resources across regions.",
        "use_cases": [
            "Locating lost testing instances easily",
            "Listing resources in a specific project",
            "Searching resources using metadata names"
        ],
        "related_services": [
            "VPC",
            "EC2",
            "S3"
        ]
    },
    {
        "id": 364,
        "name": "Systems Manager Inventory",
        "full_name": "AWS Systems Manager Inventory",
        "category": "Management",
        "difficulty": "intermediate",
        "description": "AWS Systems Manager Inventory collects metadata from managed server fleets.",
        "use_cases": [
            "Listing installed software packages on VMs",
            "Auditing server kernel version numbers",
            "Checking host application configs"
        ],
        "related_services": [
            "Systems Manager",
            "EC2",
            "Config"
        ]
    },
    {
        "id": 365,
        "name": "Managed Grafana (Management)",
        "full_name": "Amazon Managed Grafana System",
        "category": "Management",
        "difficulty": "intermediate",
        "description": "Amazon Managed Grafana System visualizes system performance metrics.",
        "use_cases": [
            "Creating charts for infrastructure reviews",
            "Building system health monitoring screens",
            "Analyzing application error patterns visually"
        ],
        "related_services": [
            "Managed Prometheus",
            "CloudWatch",
            "IAM"
        ]
    },
    {
        "id": 366,
        "name": "Managed Prometheus (Management)",
        "full_name": "Amazon Managed Prometheus System",
        "category": "Management",
        "difficulty": "intermediate",
        "description": "Amazon Managed Prometheus System collects container metrics at scale.",
        "use_cases": [
            "Tracking server performance metrics in pods",
            "Ingesting high-volume system telemetry datasets",
            "Visualizing host memory usage charts"
        ],
        "related_services": [
            "EKS",
            "Managed Grafana",
            "VPC"
        ]
    },
    {
        "id": 367,
        "name": "CloudWatch Logs Insights",
        "full_name": "Amazon CloudWatch Logs Insights",
        "category": "Management",
        "difficulty": "intermediate",
        "description": "Amazon CloudWatch Logs Insights queries log data dynamically using SQL.",
        "use_cases": [
            "Filtering application logs for error codes",
            "Calculating request rate metrics from logs",
            "Searching for specific user IP traces"
        ],
        "related_services": [
            "CloudWatch",
            "S3",
            "Athena"
        ]
    },
    {
        "id": 368,
        "name": "CloudWatch Synthetics",
        "full_name": "Amazon CloudWatch Synthetics",
        "category": "Management",
        "difficulty": "intermediate",
        "description": "Amazon CloudWatch Synthetics monitors endpoints using simulated client calls.",
        "use_cases": [
            "Pinging application homepages every minute",
            "Testing login workflows using scripts",
            "Alerting on site loading speed slowdowns"
        ],
        "related_services": [
            "CloudWatch",
            "Lambda",
            "X-Ray"
        ]
    },
    {
        "id": 369,
        "name": "CloudWatch Evidently",
        "full_name": "Amazon CloudWatch Evidently",
        "category": "Management",
        "difficulty": "intermediate",
        "description": "Amazon CloudWatch Evidently runs application A/B tests and feature flags.",
        "use_cases": [
            "Testing layout designs on users",
            "Enabling features for specific test groups",
            "Monitoring conversion rates during updates"
        ],
        "related_services": [
            "CloudWatch",
            "AppConfig",
            "X-Ray"
        ]
    },
    {
        "id": 370,
        "name": "CloudWatch RUM",
        "full_name": "Amazon CloudWatch RUM",
        "category": "Management",
        "difficulty": "advanced",
        "description": "Amazon CloudWatch RUM collects client-side application performance data.",
        "use_cases": [
            "Tracking page load times in browsers",
            "Logging JavaScript bugs from client sessions",
            "Visualizing client latency by country"
        ],
        "related_services": [
            "CloudWatch",
            "Cognito",
            "CloudFront"
        ]
    },
    {
        "id": 371,
        "name": "CloudWatch Internet Monitor",
        "full_name": "Amazon CloudWatch Internet Monitor",
        "category": "Management",
        "difficulty": "advanced",
        "description": "Amazon CloudWatch Internet Monitor monitors internet performance to your app.",
        "use_cases": [
            "Identifying ISP connectivity issues globally",
            "Tracking user loading times across cities",
            "Rerouting traffic based on local latency"
        ],
        "related_services": [
            "CloudWatch",
            "Route 53",
            "CloudFront"
        ]
    },
    {
        "id": 372,
        "name": "Systems Manager Explorer",
        "full_name": "AWS Systems Manager Explorer",
        "category": "Management",
        "difficulty": "intermediate",
        "description": "AWS Systems Manager Explorer consolidates operational data across accounts.",
        "use_cases": [
            "Viewing server patching compliance charts",
            "Tracking open incident tickets centrally",
            "Analyzing system resource counts"
        ],
        "related_services": [
            "Systems Manager",
            "Config",
            "CloudWatch"
        ]
    },
    {
        "id": 373,
        "name": "CloudWatch Application Signals",
        "full_name": "Amazon CloudWatch Application Signals",
        "category": "Management",
        "difficulty": "advanced",
        "description": "Amazon CloudWatch Application Signals automatically discovers microservice health metrics.",
        "use_cases": [
            "Monitoring request rate and error trends",
            "Tracking service level objective targets",
            "Analyzing downstream service call bugs"
        ],
        "related_services": [
            "CloudWatch",
            "X-Ray",
            "EKS"
        ]
    },
    {
        "id": 374,
        "name": "AWS Console Mobile Application",
        "full_name": "AWS Console Mobile App",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS Console Mobile App monitors resources from mobile devices.",
        "use_cases": [
            "Checking dashboard charts on phones",
            "Stopping test servers during emergencies",
            "Viewing active bill charges on the go"
        ],
        "related_services": [
            "CloudWatch",
            "Billing Console",
            "Support Center"
        ]
    },
    {
        "id": 375,
        "name": "AWS Support Center",
        "full_name": "AWS Support Center",
        "category": "Management",
        "difficulty": "beginner",
        "description": "AWS Support Center manages support cases and tracks help requests.",
        "use_cases": [
            "Filing technical support help requests",
            "Tracking system limits approval requests",
            "Chatting with AWS systems engineers"
        ],
        "related_services": [
            "Service Quotas",
            "Trusted Advisor",
            "IAM"
        ]
    },
]
