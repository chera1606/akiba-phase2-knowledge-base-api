
-- =====================================================
-- Analytical SQL Queries
-- =====================================================

-- =====================================================
-- QUERY 1: How many documents has each user created?
-- Concepts: LEFT JOIN, COUNT, GROUP BY
-- =====================================================

SELECT
    u.id,
    u.full_name,
    u.email,
    COUNT(d.id) AS total_documents
FROM users u
LEFT JOIN documents d
    ON u.id = d.author_id
GROUP BY
    u.id,
    u.full_name,
    u.email
ORDER BY total_documents DESC;

-- =====================================================
-- QUERY 2: How many documents belong to each category?
-- Concepts: LEFT JOIN, COUNT, GROUP BY
-- =====================================================

SELECT
    c.id,
    c.name AS category_name,
    COUNT(d.id) AS total_documents
FROM categories c
LEFT JOIN documents d
    ON c.id = d.category_id
GROUP BY
    c.id,
    c.name
ORDER BY total_documents DESC;

-- =====================================================
-- QUERY 3: Which tags are used most frequently?
-- Concepts: JOIN, COUNT, GROUP BY, ORDER BY
-- =====================================================

SELECT
    t.id,
    t.name AS tag_name,
    COUNT(dt.document_id) AS usage_count
FROM tags t
LEFT JOIN document_tags dt
    ON t.id = dt.tag_id
GROUP BY
    t.id,
    t.name
ORDER BY usage_count DESC, t.name ASC;

-- =====================================================
-- QUERY 4: Which users have created more than 3 documents?
-- Concepts: INNER JOIN, COUNT, GROUP BY, HAVING
-- =====================================================

SELECT
    u.id,
    u.full_name,
    COUNT(d.id) AS total_documents
FROM users u
INNER JOIN documents d
    ON u.id = d.author_id
GROUP BY
    u.id,
    u.full_name
HAVING COUNT(d.id) > 3
ORDER BY total_documents DESC;

-- =====================================================
-- QUERY 5: What is the average document content length
-- for each category?
-- Concepts: JOIN, AVG, COUNT, GROUP BY
-- =====================================================

SELECT
    c.name AS category_name,
    COUNT(d.id) AS total_documents,
    ROUND(AVG(CHAR_LENGTH(d.content)), 2)
        AS average_content_length
FROM categories c
INNER JOIN documents d
    ON c.id = d.category_id
GROUP BY
    c.id,
    c.name
ORDER BY average_content_length DESC;