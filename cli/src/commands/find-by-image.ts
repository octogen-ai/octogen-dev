import type { FindByImageRequest } from "@octogen-ai/sdk";
import { call } from "../client.js";
import { contractFlags, contractRequest } from "../contract.js";
import { ExitCode, noResult, usageError } from "../exit.js";
import { IMAGE_FIELDS } from "../fields.js";
import type { CommandSpec } from "../registry.js";

export const findByImageCommand = {
  name: "find-by-image",
  summary: "Find listings for the item in a photo",
  usage: "find-by-image --image <https-url|-> [--brand <name>]",
  notes: [
    "Use a direct public HTTPS URL or pipe standard base64 to --image -.",
    "Send one JPEG, PNG or WebP up to 8 MiB and 16 million pixels.",
    "Requires an eligible API key. Each successful search costs one More Like This unit, including empty results.",
  ],
  operations: ["findProductsByImage"] as const,
  flags: contractFlags("findProductsByImage", IMAGE_FIELDS),
  async run(context) {
    const source = context.args.string("image");
    if (!source || context.positionals.length) {
      throw usageError(
        "Supply one photo with --image <https-url|->.",
        "invalid_argument",
      );
    }
    if (source === "-" && context.args.flag("api-key-stdin")) {
      throw usageError(
        "Cannot read both the API key and the photo from stdin.",
        "conflicting_options",
      );
    }
    const image =
      source === "-"
        ? { b64: context.readStdin().replace(/\s/g, "") }
        : { url: source };
    const params = contractRequest<FindByImageRequest>(
      "findProductsByImage",
      IMAGE_FIELDS,
      context.args,
      { image },
    );
    const api = context.api();
    const page = await call(api, "POST /products/find-by-image", () =>
      api.client.findProductsByImage(params),
    );
    if (page.items.length === 0) {
      throw noResult({
        answeredWith: "200 POST /products/find-by-image with an empty items[]",
        code: "no_matches",
        data: { ...page },
        message: "No listings matched this photo.",
        serverAnswered: true,
      });
    }
    context.writer.emit({
      command: context.command,
      data: { ...page },
      exitCode: ExitCode.Success,
      human: () =>
        [
          ...(page.brandStatus === "fallback"
            ? ["No brand matches. Showing matches by photo alone."]
            : []),
          ...page.items.map(
            ({ product }) =>
              `${product.title ?? "(untitled)"}\n  ${product.productUrl}`,
          ),
        ].join("\n"),
      ok: true,
    });
    return ExitCode.Success;
  },
} satisfies CommandSpec;
