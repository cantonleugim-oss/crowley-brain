---
fontes:
  - https://github.com/stack-of-tasks/pinocchio | 80621ed3260e4c3d86b | BSD-2-Clause | 2026-12-31
---

# Pinocchio 3 → 4: itens removidos e itens obsoletos

**Removidos** (já obsoletos no Pinocchio 3): os headers e funções antigos. Por exemplo, `FrameTpl::parent` vira `parentJoint`, `previousFrame` vira `parentFrame`, e a ordem dos argumentos do construtor de `GeometryObject` mudou.

**Marcados como "Deprecate"** (obsoletos; o guia não os lista como removidos), migre para os substitutos:
- `pinocchio.hppfcl` → `pinocchio.coal` (coal substituiu o HPP-FCL);
- `WITH_HPP_FCL` e `WITH_HPP_FCL_BINDINGS` → `WITH_COLLISION`;
- `buildModelFromSdf` → `buildModelAndLegacyConstraintsFromSdf`;
- `buildModelFromMJCF(filename, root_joint, root_joint_name)` → `buildModelFromMJCFAndRootJoint` e `buildModelAndLegacyConstraintsFromMJCF`;
- `DataTpl::lastChild` → `ModelTpl::children`.

**Requisito:** Eigen 3.4 é a versão mínima.

Termos: Pinocchio porting migração removed removido deprecated obsoleto coal HPP-FCL buildModelFromMJCF

## Fontes

- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L16`: "All Pinocchio 3 deprecated functions had been removed:"
- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L7`: "All Pinocchio 3 deprecated headers had been removed:"
- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L17`: "- Replace `FrameTpl::parent` by `FrameTpl::parentJoint`"
- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L18`: "- Replace `FrameTpl::previousFrame` by `FrameTpl::parentFrame`"
- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L19`: "- Replace `GeometryObject` constructor argument order has changed"
- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L87`: "- Deprecate `pinocchio.hppfcl` replaced by `pinocchio.coal`"
- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L86`: "- Deprecate `pinocchio.WITH_HPP_FCL` and `pinocchio.WITH_HPP_FCL_BINDINGS` replaced by `pinocchio.WITH_COLLISION`"
- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L89`: "- Deprecate `buildModelFromSdf` replaced by `buildModelAndLegacyConstraintsFromSdf`"
- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L88`: "- Deprecate `buildModelFromMJCF(filename, root_joint, root_joint_name)` replaced by `buildModelFromMJCFAndRootJoint` and `buildModelAndLegacyConstraintsFromMJCF`"
- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L72`: "- Deprecate `DataTpl::lastChild` replaced by `ModelTpl::children`:"
- stack-of-tasks/pinocchio `doc/_porting/porting-3-to-4.md#L28`: "Eigen 3.4 is now the required minimum version of Eigen:"
