-- 1. INNER JOIN
SELECT b.title, t.name
FROM bookmarks AS b
JOIN bookmark_tags AS bt ON bt.bookmark_id = b.id
JOIN tags AS t ON t.id = bt.tag_id;

-- 2. LEFT JOIN
SELECT b.title, t.name
FROM bookmarks AS b
LEFT JOIN bookmark_tags AS bt ON bt.bookmark_id = b.id
LEFT JOIN tags AS t ON t.id = bt.tag_id;

-- 3. Подсчёт тегов у каждой закладки
SELECT b.title, COUNT(bt.tag_id) AS tags_count
FROM bookmarks AS b
LEFT JOIN bookmark_tags AS bt ON bt.bookmark_id = b.id
GROUP BY b.id, b.title;

COUNT(bt.tag_id) AS tags_count:
    FROM bookmarks AS b;
    LEFT JOIN bookmark_tags AS bt ON bt.bookmark_id = b.id;
    GROUP BY b.id, b.title;


BEGIN;
DELETE FROM bookmarks WHERE id = 1;
SELECT * FROM bookmark_tags;
ROLLBACK;
SELECT * FROM bookmarks;