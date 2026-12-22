CREATE TABLE IF NOT EXISTS youtube_comments (
    comment_id TEXT PRIMARY KEY,
    platform TEXT NOT NULL DEFAULT 'youtube',
    video_id TEXT NOT NULL,
    video_title TEXT,
    channel TEXT,
    video_published_at TIMESTAMPTZ,
    author TEXT,
    text TEXT NOT NULL,
    likes INTEGER NOT NULL DEFAULT 0,
    comment_published_at TIMESTAMPTZ
);