Title: The frontend
Order: 06
Summary: How the libraries and apps are laid out, and where a service, a model and a screen go.

## Libraries

Each library in `cupcake-vanilla-ng/projects/<library>/src/lib` has `models/`, `services/` and `components/`, each
with an `index.ts` that exports its files, and `src/public-api.ts` exports them all. A service extends
`BaseApiService` from `cupcake-core`, which gives it `get`, `post`, `put`, `patch` and `delete` with the field names turned
between camelCase and snake_case. From `MetadataTableService`:

```typescript
removeSamples(id: number, sampleIndices: number[]): Observable<SamplesRemovedResponse> {
  return this.post<SamplesRemovedResponse>(`${this.apiUrl}/metadata-tables/${id}/remove_samples/`, { sampleIndices });
}
```

and its model, in `models/metadata-table.ts`:

```typescript
export interface SamplesRemovedResponse {
  oldSampleCount: number;
  newSampleCount: number;
  removed: number[];
}
```

The Angular projects of `cupcake-vanilla-ng` are the libraries, named `@noatgnu/<library>`, the app
`cupcake-vanilla-ng` and `cupcake-excel-addin`.

## Apps

Screens are in `src/app/features/<area>/`, with their routes in `app.routes.ts`. Cupcake's areas are admin, billing,
home, instruments, jobs, lab-groups, metadata, plugins, protocols, storage and users. A new component is made with
`ng generate`, which also makes its spec. From Cupcake:

```bash
npx ng generate component features/jobs/job-submission/sample-removal-modal
```

```text
CREATE src/app/features/jobs/job-submission/sample-removal-modal/sample-removal-modal.scss (0 bytes)
CREATE src/app/features/jobs/job-submission/sample-removal-modal/sample-removal-modal.spec.ts (618 bytes)
CREATE src/app/features/jobs/job-submission/sample-removal-modal/sample-removal-modal.ts (240 bytes)
CREATE src/app/features/jobs/job-submission/sample-removal-modal/sample-removal-modal.html (35 bytes)
```

In a library, `ng generate` takes `--project @noatgnu/<library>`. Components use signals for their state,
`ChangeDetectionStrategy.OnPush`, and `inject()` for their services.

## Configurations

| Configuration | Calls the API at |
|---|---|
| `development` | Cupcake Vanilla: `http://localhost:8000/api/v1`; Cupcake: `https://localhost/api/v1` |
| `appliance` | `/api/v1` on the same host, as served by nginx |
