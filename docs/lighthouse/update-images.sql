UPDATE "Services" SET "ImageUrl" = '/img/nevrologia.webp'       WHERE "Slug" = 'neurology';
UPDATE "Services" SET "ImageUrl" = '/img/gynecology.webp'       WHERE "Slug" = 'gynecology';
UPDATE "Services" SET "ImageUrl" = '/img/surgery.webp'          WHERE "Slug" = 'surgery';
UPDATE "Services" SET "ImageUrl" = '/img/pediatricSurgery.webp' WHERE "Slug" = 'pediatric-surgery';
UPDATE "Doctors" SET "PhotoUrl" = replace(replace("PhotoUrl", '.png', '.webp'), '.jpg', '.webp');
SELECT "Slug", "ImageUrl" FROM "Services" ORDER BY "Id";
SELECT "FullName", "PhotoUrl" FROM "Doctors" ORDER BY "Id";
