# Prompt-file manifest

The 54 prompt files listed here are **not committed to this branch**. They are
assembled derivatives: `src/reformat_data_ft_llm_combine.py` builds each one from
the MELD release and the cue files in this directory, which *are* committed.
Together they come to 1046.6 MiB, which is more than an anonymous-review host will
accept, so they are recorded here by hash instead of by content.

This mirrors how IEMOCAP is already handled in this repository: the non-
redistributable inputs are described and the code to rebuild them is shipped, not
the bytes. See `README.md` -> *Data Preparation* and *Dynamic Prompt Construction*.

## Nothing reported depends on these files

Every number this repository backs is recomputed by `scripts/verify_paper_tables.py`
from the per-utterance `predictions` and `references` arrays in `results/`. That
verifier never opens `generative-pipeline/data/`, so all of its checks run on this
branch exactly as they do with the prompt files present. The files are needed only
to *retrain* a model, not to check a reported figure.

## Rebuilding

Naming follows the documented pattern:

```text
data/{dataset}.{split}.{kshot}shot_w{window}_{prompt_type}_{extract_llm_id}{suffix}.jsonl
```

Rebuild with the committed builder, adding the flags for the variant you want
(`--use_audio_exp`, `--use_visual_exp`, `--include_contrastive_cues`,
`--use_llm_aud_vis_desc`, `--audio_input`, `--image_input`, `--video_input`, ... as
listed in `README.md`):

```bash
python src/reformat_data_ft_llm_combine.py \
    --data_name meld --window 5 \
    --prompting_type ImplicitEmotion_V3 \
    --extract_prompting_llm_id qwen_3_14b \
    --data_folder ./data --re_gen_data \
    [variant flags]
```

`scripts/train_llm_embed.sh` and the `--train_file` / `--test_file` defaults in
`src/qwen3_embedding_mlp_emotion.py` point at files from this list, so rebuild the
ones you need before running them.

## Verifying a rebuild

`prompt_files.sha256` in this directory is in `sha256sum` format. After rebuilding,
check a file against the copy used for the reported runs:

```bash
sha256sum -c prompt_files.sha256 --ignore-missing
```

Line counts are given below so a partial rebuild is easy to spot.

## The files

| File | Variant suffix | MiB | Lines | SHA-256 |
|---|---|---:|---:|---|
| `meld.test.0shot_w5_ImplicitEmotion_V3.jsonl` | `(base)` | 7.9 | 2,609 | `9ac8c32351c6483cc1d26062b0df255a9ed3ba8aed6154c119db9cf2ed547aa4` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b.jsonl` | `(base)` | 7.9 | 2,609 | `9ac8c32351c6483cc1d26062b0df255a9ed3ba8aed6154c119db9cf2ed547aa4` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud.jsonl` | `_Aud` | 9.1 | 2,609 | `9ba38b5561b5f092735e2cbf5b5adaadbe2892856a5134605de498618da2e37b` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Omni.jsonl` | `_Aud_Omni` | 10.9 | 2,609 | `08e7fbfb53ef291b1fe30a8a0226e426af2fbb0ac2f2711539414e2b97ad99aa` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis.jsonl` | `_Aud_Vis` | 10.3 | 2,609 | `4f4d4dc12c388b0f84158141b84d675a192ed271a9cca28212d604836a85694b` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_Aux_Labels.jsonl` | `_Aud_Vis_Aux_Labels` | 10.6 | 2,609 | `9f0437eccda4cca17cac37815fcc86eebbe443951e66227b3f89db127880d64d` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_Omni.jsonl` | `_Aud_Vis_Omni` | 12.2 | 2,609 | `a5c9e6449e9be73a4eb744673df8b7065caddeb1a6e6b0280675d9761235ceae` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_Omni_text_only.jsonl` | `_Aud_Vis_Omni_text_only` | 10.8 | 2,609 | `be59232f4480e369eeccd7298212027675fcb6ca93cadc48f453c23c55a69d38` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_con.jsonl` | `_Aud_Vis_con` | 12.1 | 2,609 | `d6d50bebc40ef6441d392afd14f744526d257685a6c1196274a0106bce7ef96a` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_LLM_Aud_Vis_Desc.jsonl` | `_LLM_Aud_Vis_Desc` | 10.9 | 2,609 | `d3e13b70bb2d3e0f715f3b6b581b9b2243caa78ee57186b8441a98598e1f59eb` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_LLM_Aud_Vis_Desc_con.jsonl` | `_LLM_Aud_Vis_Desc_con` | 12.5 | 2,609 | `9ef3e1668f82e674ba908cae442a1a85daf106c32f6e9d4e0e3ef6436bf8f4f1` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Omni.jsonl` | `_Omni` | 9.7 | 2,609 | `0ae93127fa44dc37272c6b4341099da74adca1fb2ae79b8ebd37b1cc28ab1f6d` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Vis.jsonl` | `_Vis` | 9.2 | 2,609 | `1ac8dcc997a37e6a0f2d8a37d57972d38efa201f7149002309915059da8179cf` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Vis_Omni.jsonl` | `_Vis_Omni` | 11.0 | 2,609 | `16ef538f8e88729eb518fd3f4ce9767dbd1953ee5cfbaaceb5f274cd77d983dc` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_audio_Aud_Vis_Omni.jsonl` | `_audio_Aud_Vis_Omni` | 12.6 | 2,609 | `e52436ade1867bd6e0aa602d0b4ff63a4dcfb0134254d2654228f9c01c8d4bfd` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_image_Aud_Vis_Omni.jsonl` | `_image_Aud_Vis_Omni` | 12.5 | 2,609 | `a2a4b9e769da21a73cd2d43ff77cd633f72d929477481bda8027be544a12937a` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_image_audio_Aud_Vis_Omni.jsonl` | `_image_audio_Aud_Vis_Omni` | 13.2 | 2,609 | `c18a662445309293736985816372998498f844bf0821e156d87d4bf3ff0f9866` |
| `meld.test.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_video_image_Aud_Vis_Omni.jsonl` | `_video_image_Aud_Vis_Omni` | 13.2 | 2,609 | `f5bc9c042f4b11fa80728c30c09151aabc3403ca1fd4f7efbac1d700c1dcb8b3` |
| `meld.train.0shot_w5_ImplicitEmotion_V3.jsonl` | `(base)` | 30.1 | 9,988 | `29520eee81367ef8eb0460242f9576a1b5e8eeb5007176e89d6f623c6b2c422c` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b.jsonl` | `(base)` | 30.1 | 9,988 | `29520eee81367ef8eb0460242f9576a1b5e8eeb5007176e89d6f623c6b2c422c` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud.jsonl` | `_Aud` | 34.6 | 9,988 | `7f2e0f64e76e7ce108fc5f0761428ae10d8ee8859e153f4eb7a6d71357e51720` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Omni.jsonl` | `_Aud_Omni` | 44.9 | 9,988 | `c98926941b9e2fbd8f439f1deb33b9647ecf9c004995daaf43ccf36eba7874c8` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis.jsonl` | `_Aud_Vis` | 39.5 | 9,988 | `f9c38466c42196a8558ea53e7e83a2f2e08bcfa88e07c8d50d34a4adcc80b69d` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_Aux_Labels.jsonl` | `_Aud_Vis_Aux_Labels` | 40.5 | 9,988 | `11e034328f4c475017ae85a617f7f45b53defbcc60f303cb37a77b0453519fc9` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_Omni.jsonl` | `_Aud_Vis_Omni` | 49.8 | 9,988 | `f78ec2ae7d7b75a8af965a7fd22d47f2676a7f68eaa5bbf7f43c57ce0d9d2e0a` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_Omni_text_only.jsonl` | `_Aud_Vis_Omni_text_only` | 44.5 | 9,988 | `fc9a15e93dd99dec3603c1925093bc7c52d268b3365e84291224311982b76aa7` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_con.jsonl` | `_Aud_Vis_con` | 46.3 | 9,988 | `e5b9f678d4eb1faef4ac66bee344f9b0bad1511d76bebc0f22aa17c44f6d77dd` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_LLM_Aud_Vis_Desc.jsonl` | `_LLM_Aud_Vis_Desc` | 41.6 | 9,988 | `fbc828bfe3b518084484e8fd54eae727258e8cbec88388cbe9082099cc974d77` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_LLM_Aud_Vis_Desc_con.jsonl` | `_LLM_Aud_Vis_Desc_con` | 47.9 | 9,988 | `296d109cd77634e9e1a59308bb672945e7867ecc36e058c9e63243f1d009152e` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Omni.jsonl` | `_Omni` | 40.2 | 9,988 | `9c9502c83dda667486487c9a342d1d836ee0cd81e74f7e894e14ea2e522d9588` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Vis.jsonl` | `_Vis` | 35.0 | 9,988 | `d72c02dfbba9b70c5222c68ee98dd8c954b3bf4c6a381c959175cec5b8c762d0` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Vis_Omni.jsonl` | `_Vis_Omni` | 45.1 | 9,988 | `b0f383a7569250d9d4d69d18c935eb78e70732fafa5b9e6289080e8eeab4ec13` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_audio_Aud_Vis_Omni.jsonl` | `_audio_Aud_Vis_Omni` | 48.1 | 9,988 | `d32dd11d1050400486a005cc24fc81ebcd8623b4d55efd7e3c84ac79cabca771` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_image_Aud_Vis_Omni.jsonl` | `_image_Aud_Vis_Omni` | 47.7 | 9,988 | `c731ef230652fe8ddd4403b1b29816ab612a9ddc1fbdfdd7cd334e0a0ff92064` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_image_audio_Aud_Vis_Omni.jsonl` | `_image_audio_Aud_Vis_Omni` | 50.5 | 9,988 | `5b7b0b34d5293df438309d5bf71dca8521c8529557b9dd42860ee160b6276ba1` |
| `meld.train.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_video_image_Aud_Vis_Omni.jsonl` | `_video_image_Aud_Vis_Omni` | 50.3 | 9,988 | `1daee962dd08e3cb5a956b12af037794154ea278c30921e7a9a63611b4d11b24` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3.jsonl` | `(base)` | 3.3 | 1,108 | `5f94bc49cb4d032ffde181194bac7df6547a4d7085f1d768266101f447f4dbc0` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b.jsonl` | `(base)` | 3.3 | 1,108 | `5f94bc49cb4d032ffde181194bac7df6547a4d7085f1d768266101f447f4dbc0` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud.jsonl` | `_Aud` | 3.8 | 1,108 | `57bcf8df737ac54abc294a47ae60ee13b3a4dc22b00d5fd4dc4bf4cd13f520ef` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Omni.jsonl` | `_Aud_Omni` | 4.6 | 1,108 | `6de8595dbd0b2e37760ec383a8f1d4b46de94988c02661e9c3983fcf2568b9f5` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis.jsonl` | `_Aud_Vis` | 4.4 | 1,108 | `0c583b0989a02a12fdfa67c13018d201e830401cc4e870e73728ee9e6c13d2b2` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_Aux_Labels.jsonl` | `_Aud_Vis_Aux_Labels` | 4.5 | 1,108 | `4d0edf51ffd7ac5733efacff1d737964ff3cb5d978fd68bdfbcc799706316fe3` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_Omni.jsonl` | `_Aud_Vis_Omni` | 5.2 | 1,108 | `4380d222ad679fd13b3e1d19358ebff314401834aebba0297e8b970202e295dd` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_Omni_text_only.jsonl` | `_Aud_Vis_Omni_text_only` | 4.6 | 1,108 | `4be75dd9479075a0d57fb401c87fccf1abaa69ab2b15dcac869ee09512c17e83` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Aud_Vis_con.jsonl` | `_Aud_Vis_con` | 5.1 | 1,108 | `234b4e2f4275f18e846ea039b72696d1a07a262eab4e66a0ad0292829ba17486` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_LLM_Aud_Vis_Desc.jsonl` | `_LLM_Aud_Vis_Desc` | 4.6 | 1,108 | `ab2b6f9307f2cccb917126d9d932124cd2f7f44eb562351db4b2055ef6298658` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_LLM_Aud_Vis_Desc_con.jsonl` | `_LLM_Aud_Vis_Desc_con` | 5.3 | 1,108 | `3a771a704f02835c744a0a17f19ce76d99a804ae6bff1079671a239c2242182f` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Omni.jsonl` | `_Omni` | 4.1 | 1,108 | `9ecf9aaa53c052c80e81568e49dcb22019ad0bee7d94b6fd5192f803533014b7` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Vis.jsonl` | `_Vis` | 3.9 | 1,108 | `d3b9410e54dc48ead379d8197b560f4311b2c6270260f5f81aaf7a996b9c324d` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_Vis_Omni.jsonl` | `_Vis_Omni` | 4.6 | 1,108 | `101cc3343e51d641347a3f02c7c72bfec3aabd52d23e810414373467b7e45b0f` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_audio_Aud_Vis_Omni.jsonl` | `_audio_Aud_Vis_Omni` | 5.3 | 1,108 | `1ae15272f05276c984e5c6c0237e850c2febe943e9ef100f8d8ec36400a39935` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_image_Aud_Vis_Omni.jsonl` | `_image_Aud_Vis_Omni` | 5.3 | 1,108 | `8a940b1f0c8f8b62b6c7471a64ea67916a770b053cd2bf1f120b79c2a96749c6` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_image_audio_Aud_Vis_Omni.jsonl` | `_image_audio_Aud_Vis_Omni` | 5.6 | 1,108 | `a22daf4b60f7fa1e6be73d59f88357eb3f856373e4affbbc6aea251641723738` |
| `meld.valid.0shot_w5_ImplicitEmotion_V3_qwen_3_14b_video_image_Aud_Vis_Omni.jsonl` | `_video_image_Aud_Vis_Omni` | 5.6 | 1,108 | `ed21a67d696c824981497b7fe2d051a8898e7f7448f94de98f53fae6ce0633bc` |

**54 files, 1046.6 MiB, 246,690 lines in total.**
