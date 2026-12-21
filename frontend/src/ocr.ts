export async function extract(file: File) {
  if (
    !["image/png", "image/jpeg"].includes(file.type) ||
    file.size > 5 * 1024 * 1024
  )
    throw Error("Choose a PNG or JPEG up to 5 MB.");
  const bytes = new Uint8Array(await file.slice(0, 8).arrayBuffer());
  if (
    file.type === "image/png"
      ? bytes.join() !== "137,80,78,71,13,10,26,10"
      : bytes[0] !== 255 || bytes[1] !== 216
  )
    throw Error("Invalid image format.");
  const image = await createImageBitmap(file).catch(() => {
    throw Error("Unable to read this image.");
  });
  const pixels = image.width * image.height;
  image.close();
  if (pixels > 16000000)
    throw Error("Crop the screenshot to under 16 megapixels.");
  const { createWorker } = await import("tesseract.js");
  const worker = await createWorker("eng", 1, {
    workerPath: "/ocr/worker.js",
    corePath: "/ocr/core.js",
    langPath: "/ocr",
    workerBlobURL: false,
  });
  try {
    const { data } = await worker.recognize(file);
    if (!data.text.trim())
      throw Error("No text found. Use a clearer screenshot.");
    return data.text.trim();
  } finally {
    await worker.terminate();
  }
}
