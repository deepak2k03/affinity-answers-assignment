-- Q2(a): Number of Acacia plant types
SELECT COUNT(DISTINCT ncbi_id) AS acacia_types
FROM taxonomy
WHERE scientific_name LIKE 'Acacia%';


-- Q2(b): Wheat species with the longest DNA sequence
SELECT t.scientific_name,
       r.length AS dna_length
FROM taxonomy t
JOIN rfamseq r
  ON t.ncbi_id = r.ncbi_id
WHERE t.scientific_name LIKE '%Triticum%'
ORDER BY r.length DESC
LIMIT 1;


-- Q2(c): Paginated family list (9th page, 15 per page)
SELECT
    f.rfam_acc,
    f.rfam_id,
    MAX(r.length) AS max_sequence_length
FROM family f
JOIN full_region fr
    ON f.rfam_acc = fr.rfam_acc
JOIN rfamseq r
    ON fr.rfamseq_acc = r.rfamseq_acc
GROUP BY f.rfam_acc, f.rfam_id
HAVING MAX(r.length) > 1000000
ORDER BY max_sequence_length DESC
LIMIT 15 OFFSET 120;
