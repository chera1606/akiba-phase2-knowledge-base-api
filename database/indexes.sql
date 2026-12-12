
-- =====================================================
-- Database Indexes
-- PostgreSQL
-- =====================================================

-- Index for filtering documents by category.
CREATE INDEX IF NOT EXISTS idx_documents_category_id
ON documents(category_id);

-- Index for finding documents created by a user.
CREATE INDEX IF NOT EXISTS idx_documents_author_id
ON documents(author_id);

-- Index for finding documents associated with a tag.
CREATE INDEX IF NOT EXISTS idx_document_tags_tag_id
ON document_tags(tag_id);