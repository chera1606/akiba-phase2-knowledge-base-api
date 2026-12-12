-- =====================================================
-- Knowledge Base / Support Docs API
-- Sample Data (Seed Script)
-- =====================================================

BEGIN;

-- =====================================================
-- 1. USERS
-- =====================================================

INSERT INTO users (full_name, email, password_hash)
VALUES
(
    'Alex Johnson',
    'alex@example.com',
    'demo_hash_alex_not_for_authentication'
),
(
    'Sara Ahmed',
    'sara@example.com',
    'demo_hash_sara_not_for_authentication'
),
(
    'Daniel Bekele',
    'daniel@example.com',
    'demo_hash_daniel_not_for_authentication'
),
(
    'Maya Chen',
    'maya@example.com',
    'demo_hash_maya_not_for_authentication'
),
(
    'Samuel Tesfaye',
    'samuel@example.com',
    'demo_hash_samuel_not_for_authentication'
)
ON CONFLICT (email) DO NOTHING;

-- =====================================================
-- 2. CATEGORIES
-- =====================================================

INSERT INTO categories (name, slug, description)
VALUES
(
    'Programming',
    'programming',
    'Programming languages, concepts, and development tutorials.'
),
(
    'Backend Development',
    'backend-development',
    'Server-side development and backend technologies.'
),
(
    'Database Systems',
    'database-systems',
    'Database design, SQL, PostgreSQL, and data management.'
),
(
    'API Development',
    'api-development',
    'REST APIs, authentication, and API design principles.'
),
(
    'Software Engineering',
    'software-engineering',
    'Software architecture, testing, Git, and engineering practices.'
)
ON CONFLICT (slug) DO NOTHING;

-- =====================================================
-- 3. TAGS
-- =====================================================

INSERT INTO tags (name, slug)
VALUES
('Python', 'python'),
('Django', 'django'),
('PostgreSQL', 'postgresql'),
('REST API', 'rest-api'),
('Authentication', 'authentication'),
('Testing', 'testing'),
('SQL', 'sql'),
('Database Design', 'database-design'),
('Performance', 'performance'),
('Security', 'security'),
('Git', 'git'),
('Software Architecture', 'software-architecture')
ON CONFLICT (slug) DO NOTHING;

-- =====================================================
-- 4. DOCUMENTS
-- =====================================================

INSERT INTO documents (
    title,
    slug,
    summary,
    content,
    status,
    author_id,
    category_id,
    published_at
)
SELECT
    d.title,
    d.slug,
    d.summary,
    d.content,
    d.status,
    u.id,
    c.id,
    CASE
        WHEN d.status = 'published' THEN CURRENT_TIMESTAMP
        ELSE NULL
    END
FROM (
    VALUES

    (
        'Python Virtual Environments',
        'python-virtual-environments',
        'Understanding Python virtual environments and dependency isolation.',
        'Python virtual environments allow developers to isolate project dependencies. The venv module can create an independent environment for each project.',
        'published',
        'alex@example.com',
        'programming'
    ),

    (
        'Python Data Types and Variables',
        'python-data-types',
        'An introduction to Python variables and built-in data types.',
        'Python provides several built-in data types including integers, floats, strings, booleans, lists, tuples, dictionaries, and sets. Variables reference values stored during program execution.',
        'published',
        'sara@example.com',
        'programming'
    ),

    (
        'Getting Started with Django',
        'getting-started-django',
        'Learn the fundamentals of building web applications with Django.',
        'Django is a Python web framework that provides features for routing, models, templates, authentication, and database interaction. A Django project can contain multiple applications.',
        'published',
        'daniel@example.com',
        'backend-development'
    ),

    (
        'Django Models and Migrations',
        'django-models-migrations',
        'Understand Django models and database migrations.',
        'Django models define the structure of application data using Python classes. Migrations track changes to models and apply those changes to the database.',
        'published',
        'maya@example.com',
        'backend-development'
    ),

    (
        'Building REST APIs with Django REST Framework',
        'building-rest-apis-drf',
        'Learn how to build RESTful APIs using Django REST Framework.',
        'Django REST Framework provides serializers, views, authentication, permissions, and other tools for building REST APIs. Serializers convert complex data into representations suitable for API responses.',
        'published',
        'samuel@example.com',
        'api-development'
    ),

    (
        'Token Authentication for REST APIs',
        'token-authentication-rest-apis',
        'An introduction to token-based authentication in REST APIs.',
        'Token authentication allows clients to authenticate requests using credentials represented by tokens. Tokens must be protected and validated by the server before granting access to protected resources.',
        'published',
        'alex@example.com',
        'api-development'
    ),

    (
        'PostgreSQL Fundamentals',
        'postgresql-fundamentals',
        'Understand relational databases and PostgreSQL fundamentals.',
        'PostgreSQL is an open-source relational database management system. It supports SQL, transactions, constraints, indexes, and advanced data types.',
        'published',
        'sara@example.com',
        'database-systems'
    ),

    (
        'Designing Relational Databases',
        'designing-relational-databases',
        'Learn how to design normalized relational database structures.',
        'Relational database design organizes information into related tables. Normalization helps reduce duplication and improve data consistency. Relationships are implemented using primary and foreign keys.',
        'published',
        'daniel@example.com',
        'database-systems'
    ),

    (
        'Primary and Foreign Keys Explained',
        'primary-foreign-keys',
        'Understand primary keys and foreign keys in relational databases.',
        'A primary key uniquely identifies each row in a table. A foreign key references a key in another table and helps maintain referential integrity.',
        'published',
        'maya@example.com',
        'database-systems'
    ),

    (
        'SQL JOINs Explained',
        'sql-joins-explained',
        'Learn how SQL JOIN operations combine data from multiple tables.',
        'SQL JOIN operations retrieve related information from multiple tables. Common types include INNER JOIN, LEFT JOIN, RIGHT JOIN, and FULL OUTER JOIN.',
        'published',
        'samuel@example.com',
        'database-systems'
    ),

    (
        'Database Indexes and Query Performance',
        'database-indexes-query-performance',
        'Understand how database indexes improve query performance.',
        'Database indexes help PostgreSQL locate records without scanning every row in a table. Index selection should be based on query patterns and measured performance.',
        'published',
        'alex@example.com',
        'database-systems'
    ),

    (
        'Writing Effective SQL Constraints',
        'sql-constraints',
        'Understand NOT NULL, UNIQUE, CHECK, and foreign key constraints.',
        'Database constraints enforce rules on stored data. NOT NULL prevents missing values, UNIQUE prevents duplicates, CHECK validates conditions, and FOREIGN KEY maintains relationships.',
        'published',
        'sara@example.com',
        'database-systems'
    ),

    (
        'API Error Handling Best Practices',
        'api-error-handling',
        'Learn how to handle API errors consistently.',
        'Well-designed APIs return meaningful HTTP status codes and structured error responses. Consistent error handling makes APIs easier for clients to understand and debug.',
        'published',
        'daniel@example.com',
        'api-development'
    ),

    (
        'API Pagination and Filtering',
        'api-pagination-filtering',
        'Learn techniques for paginating and filtering API results.',
        'Pagination divides large result sets into manageable pages. Filtering allows API clients to retrieve only records matching specified conditions.',
        'draft',
        'maya@example.com',
        'api-development'
    ),

    (
        'Unit Testing Python Applications',
        'unit-testing-python',
        'Introduction to unit testing Python applications.',
        'Unit testing verifies individual functions and components. Python developers commonly use unittest or pytest to write and execute automated tests.',
        'published',
        'samuel@example.com',
        'programming'
    ),

    (
        'Testing Django REST APIs',
        'testing-django-apis',
        'Learn how to test Django REST API endpoints.',
        'API tests verify endpoint behavior, response status codes, authentication requirements, input validation, and expected response data.',
        'published',
        'alex@example.com',
        'backend-development'
    ),

    (
        'Git Branching for Team Development',
        'git-branching-team',
        'Understand feature branches and collaborative Git workflows.',
        'Git branches allow developers to work on features independently. Pull requests provide a way to review and integrate changes into shared branches.',
        'published',
        'sara@example.com',
        'software-engineering'
    ),

    (
        'Secure Password Storage',
        'secure-password-storage',
        'Understand password hashing and secure credential storage.',
        'Passwords should never be stored as plain text. Applications should use established password hashing algorithms such as Argon2id, bcrypt, or scrypt.',
        'published',
        'daniel@example.com',
        'software-engineering'
    ),

    (
        'Introduction to Software Architecture',
        'intro-software-architecture',
        'Learn fundamental software architecture concepts.',
        'Software architecture describes the high-level structure of a software system and how its components interact. Good architecture supports maintainability and scalability.',
        'draft',
        'maya@example.com',
        'software-engineering'
    ),

    (
        'Debugging Python Applications',
        'debugging-python',
        'Learn practical techniques for debugging Python programs.',
        'Debugging helps developers identify and resolve unexpected application behavior. Breakpoints, stack traces, logging, and automated tests are useful debugging tools.',
        'archived',
        'samuel@example.com',
        'programming'
    )

) AS d(title, slug, summary, content, status, author_email, category_slug)

JOIN users u
    ON u.email = d.author_email

JOIN categories c
    ON c.slug = d.category_slug

ON CONFLICT (slug) DO NOTHING;

-- =====================================================
-- 5. DOCUMENT_TAGS
-- Associates documents with their tags.
-- =====================================================

INSERT INTO document_tags (document_id, tag_id)
SELECT
    d.id,
    t.id
FROM (
    VALUES
    ('python-virtual-environments', 'python'),
    ('python-virtual-environments', 'software-architecture'),
    ('python-data-types', 'python'),
    ('getting-started-django', 'django'),
    ('getting-started-django', 'python'),
    ('django-models-migrations', 'django'),
    ('django-models-migrations', 'database-design'),
    ('building-rest-apis-drf', 'django'),
    ('building-rest-apis-drf', 'rest-api'),
    ('token-authentication-rest-apis', 'authentication'),
    ('token-authentication-rest-apis', 'security'),
    ('postgresql-fundamentals', 'postgresql'),
    ('postgresql-fundamentals', 'sql'),
    ('designing-relational-databases', 'database-design'),
    ('designing-relational-databases', 'sql'),
    ('primary-foreign-keys', 'database-design'),
    ('primary-foreign-keys', 'postgresql'),
    ('sql-joins-explained', 'sql'),
    ('sql-joins-explained', 'postgresql'),
    ('database-indexes-query-performance', 'postgresql'),
    ('database-indexes-query-performance', 'performance'),
    ('sql-constraints', 'sql'),
    ('sql-constraints', 'database-design'),
    ('api-error-handling', 'rest-api'),
    ('api-error-handling', 'testing'),
    ('api-pagination-filtering', 'rest-api'),
    ('unit-testing-python', 'python'),
    ('unit-testing-python', 'testing'),
    ('testing-django-apis', 'django'),
    ('testing-django-apis', 'testing'),
    ('git-branching-team', 'git'),
    ('git-branching-team', 'software-architecture'),
    ('secure-password-storage', 'authentication'),
    ('secure-password-storage', 'security'),
    ('intro-software-architecture', 'software-architecture'),
    ('debugging-python', 'python'),
    ('debugging-python', 'testing')
) AS dt(document_slug, tag_slug)

JOIN documents d
    ON d.slug = dt.document_slug

JOIN tags t
    ON t.slug = dt.tag_slug

ON CONFLICT (document_id, tag_id) DO NOTHING;

COMMIT;