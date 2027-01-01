---
title: Cần gạt và tay quay
form: 2
quote: "Chúng cháu phân định ai đến trước bằng cách cùng chạy qua cửa. Cánh cửa không qua khỏi."
by: "Oliver nói với bác thợ mộc"
---

Cỗ máy thứ hai được đặt cạnh cỗ máy thứ nhất, và giờ đây hai cỗ máy cùng làm việc trên một vết phấn. Oliver giữ cần gạt. Cần gạt để yên hai số đầu và nhân đôi số thứ ba. Alice giữ tay quay. Tay quay tráo hai số đầu cho nhau và nhân ba số thứ ba.

Hai bạn đặt một vết phấn ở $(1;\ 0;\ 1)$ rồi cùng bắt tay vào việc. Khi hơi nước tan, vết phấn nằm ở $(0;\ 1;\ 6)$.

"Tớ làm trước," Oliver nói.

"Không phải," Alice nói. "Tớ quay xong cậu mới gạt."

Ai cũng tin chắc mình đúng, mà nhân chứng duy nhất là vết phấn. Vết phấn không biết nói. Nhưng nó có ba con số, và một thám tử giỏi nhìn đoạn kết là đọc ra được đoạn đầu. Vậy ta hãy hỏi cung vết phấn. Ai làm trước?

## Hai câu chuyện, một kết cục

Giả sử Oliver làm trước. Cần gạt đưa $(1;\ 0;\ 1)$ đến $(1;\ 0;\ 2)$, sau đó tay quay đưa đến $(0;\ 1;\ 6)$.

Giả sử Alice làm trước. Tay quay cho $(0;\ 1;\ 3)$, rồi cần gạt đưa điểm này đến $(0;\ 1;\ 6)$.

![Hình 1. Hai con đường xuất phát từ (1; 0; 1). Một đường bắt đầu bằng cần gạt, một đường bắt đầu bằng tay quay, và cả hai kết thúc ở cùng một chỗ.](figs/01-vi.svg)

Hai câu chuyện có cùng kết cục, nên vết phấn không giúp được gì. Hay một vết phấn khác thì giúp được? Với vết phấn $(x;\ y;\ z)$, gạt trước rồi quay cho $(y;\ x;\ 6z)$, mà quay trước rồi gạt cũng cho $(y;\ x;\ 6z)$. Trong cả không gian không có vết phấn nào phân xử được vụ này.

Với những cỗ máy khác thì không như vậy. Đây là hai cỗ máy trên mặt phẳng. Máy đẩy đưa $(x;\ y)$ đến $(x+y;\ y)$. Máy kéo giãn đưa $(x;\ y)$ đến $(x;\ 2y)$. Chỉ cần một vết phấn ở $(0;\ 1)$ là lộ ngay:

| Hai cỗ máy | Xuất phát | Theo một thứ tự | Theo thứ tự kia | Nhìn kết cục có biết ai trước? |
|---|---|---|---|---|
| Cần gạt và tay quay | $(1;\ 0;\ 1)$ | $(1;\ 0;\ 2)$, rồi $(0;\ 1;\ 6)$ | $(0;\ 1;\ 3)$, rồi $(0;\ 1;\ 6)$ | không |
| Máy đẩy và máy kéo giãn | $(0;\ 1)$ | $(1;\ 1)$, rồi $(1;\ 2)$ | $(0;\ 2)$, rồi $(2;\ 2)$ | có |

![Hình 2. Máy đẩy và máy kéo giãn. Từ vết phấn (0; 1), hai thứ tự dẫn đến hai chỗ khác nhau.](figs/02-vi.svg)

Nếu với mọi vết phấn, hai cỗ máy $S$ và $T$ cho cùng kết quả theo cả hai thứ tự, ta nói chúng **giao hoán**. Ta viết $ST=TS$. Ở đây $ST$ nghĩa là $T$ làm trước, $S$ làm sau, vì cỗ máy đứng sát vết phấn thì làm trước, như trong $S(T\mathbf v)$.

::: {.verse}
**Ai vào trước?**

| Giày kia cãi với giày này:
| "Tôi vào chân trước, rồi ngay đến mày."
| Hỏi chân, chân chẳng biết hay,
| Hỏi sàn, sàn chỉ nằm ngay ra nhìn.
|
| Tất nằm trong biết mà im:
| Đôi giày xỏ hết, chớ tin chiếc nào.
| Tất mà xỏ cuối thì sao?
| Cả đường ngoái lại, đứa nào cũng hay.
:::

## Tay quay giữ những gì của cần gạt

Có thể bạn nghĩ rằng giao hoán chỉ là một chút lịch sự giữa hai cỗ máy. Thật ra điều ấy nói lên nhiều hơn hẳn: nó nói về những căn phòng.

Hãy lấy những vết phấn mà cần gạt để yên. Số thứ ba của chúng bằng 0, nên chúng phủ kín mặt sàn. Bây giờ bạn hãy quên tay quay làm gì, và chỉ nhớ rằng tay quay giao hoán với cần gạt. Tay quay có thể đưa một vết phấn $\mathbf u$ trên sàn đến đâu?

$$S(T\mathbf u)=T(S\mathbf u)=T\mathbf u$$

Cần gạt để yên $\mathbf u$, nên vế giữa chỉ còn là $T\mathbf u$. Mà hai đầu của dòng này nói rằng cần gạt cũng để yên $T\mathbf u$. Vậy $T\mathbf u$ nằm trên sàn. Tay quay buộc phải giữ mặt sàn, và ta biết được điều đó mà không cần nhìn tấm biển của tay quay.

![Hình 3. Cần gạt để yên mọi vết phấn trên sàn. Tay quay có thể dời một vết phấn u như thế, nhưng chỉ đến một chỗ khác cũng ở trên sàn.](figs/03-vi.svg)

Chẳng có gì phụ thuộc vào số 1 cả. Nếu cần gạt kéo giãn $\mathbf u$ với hệ số $\lambda$ thì $S(T\mathbf u)=T(\lambda\mathbf u)=\lambda\,T\mathbf u$, nên $T\mathbf u$ cũng được kéo giãn với đúng hệ số $\lambda$ ấy. Nói thành lời: *mỗi không gian riêng của cỗ máy này là một căn phòng của cỗ máy kia*. Hạt nhân là trường hợp $\lambda=0$. Ảnh cũng là một căn phòng, vì $T(S\mathbf x)=S(T\mathbf x)$ lại là một kết quả của $S$.

Máy đẩy không làm được như thế. Đường thẳng dọc theo $(0;\ 1)$ là một không gian riêng của máy kéo giãn, mà máy đẩy lại đưa $(0;\ 1)$ đến $(1;\ 1)$, ra ngoài đường ấy. Đây là thêm một chứng minh rằng hai máy này không giao hoán.

## Những thanh hợp với cả hai

Cần gạt bằng lòng với ba thanh $(1;\ 0;\ 0)$, $(0;\ 1;\ 0)$ và $(0;\ 0;\ 1)$. Thanh nào cũng ở lại trên đường thẳng của mình. Tay quay có bằng lòng với chúng không?

Không. Tay quay đưa $(1;\ 0;\ 0)$ đến $(0;\ 1;\ 0)$. Vector riêng của máy này không nhất thiết là vector riêng của máy kia. Nhưng mặt sàn là một căn phòng của tay quay, nên trên sàn, tay quay là một cỗ máy nhỏ chuyên tráo hai số cho nhau. Ta cứ tìm các đường thẳng của máy trong căn phòng này. Vết phấn $(1;\ 1;\ 0)$ đứng yên, còn $(1;\ -1;\ 0)$ đi đến $(-1;\ 1;\ 0)$. Với cần gạt, mọi vết phấn trên sàn đều tốt như nhau, nên cần gạt không phản đối.

| Thanh | Cần gạt | Tay quay |
|---|---|---|
| $(1;\ 1;\ 0)$ | kéo giãn với hệ số 1 | kéo giãn với hệ số 1 |
| $(1;\ -1;\ 0)$ | kéo giãn với hệ số 1 | kéo giãn với hệ số $-1$ |
| $(0;\ 0;\ 1)$ | kéo giãn với hệ số 2 | kéo giãn với hệ số 3 |

![Hình 4. Mặt sàn nhìn từ trên xuống. Tay quay đưa thanh (1; 0) đến (0; 1), ra khỏi đường thẳng của thanh ấy. Hai đường thẳng của (1; 1) và (1; −1) thì được giữ lại.](figs/04-vi.svg)

Với ba thanh này, cả hai tấm biển đều là ma trận đường chéo, một tấm có $1,1,2$, tấm kia có $1,-1,3$. Và bây giờ ta *nhìn thấy* vì sao thứ tự không quan trọng. Mỗi thanh chỉ bị nhân lên, một lần với số này, một lần với số kia, mà nhân các số thì theo thứ tự nào cũng được.

## Chung một bộ tủ

Cách tìm này có lần nào cũng thành công không? Ta làm lại với hai cỗ máy $S$ và $T$ giao hoán, và cho phép dùng số phức. $S$ có một trị riêng, nên có một không gian riêng. $T$ giữ căn phòng ấy, và là một cỗ máy ở trong phòng, $T$ có một vector riêng ngay tại đó. Thanh này hợp với cả hai. Vậy trên $\mathbb C$, hai cỗ máy giao hoán luôn có một vector riêng chung.

Giờ ta làm tiếp như ở truyện trước. Đóng đường thẳng chung lại. Hai cỗ máy còn lại trên các nan mành vẫn giao hoán, nên cũng có một đường thẳng chung. Lại đóng, lại làm tiếp. Cuối cùng ta được *một* bộ tủ lồng nhau dùng cho cả hai cỗ máy. Với các thanh xếp theo thứ tự ấy, cả hai tấm biển đều có dạng tam giác.

Có phải lúc nào cũng đặt được các tủ cạnh nhau? Không, và lý do rất đơn giản: có thể một trong hai cỗ máy, dù chỉ có một mình, cũng đã không cho phép. Máy đẩy và máy đẩy đôi, với hai hàng $1\ 2$ và $0\ 1$, giao hoán với nhau, vì thứ tự nào cũng cho máy đẩy ba. Nhưng mỗi máy chỉ có một đường thẳng.

Còn nếu riêng từng máy đã có đủ vector riêng để lập một cơ sở, thì có một cơ sở hợp với cả hai. Chỉ một điểm cần cẩn thận. Ta biết $T$ có đủ vector riêng trong cả không gian. *Trong căn phòng* thì có đủ không? Lấy một vết phấn $\mathbf u$ trong phòng và tách thành $\mathbf x_1+\mathbf x_2$, hai phần được $T$ kéo giãn với hai hệ số khác nhau $\mu_1$ và $\mu_2$. Khi đó $T\mathbf u-\mu_2\mathbf u=(\mu_1-\mu_2)\mathbf x_1$. Vế trái nằm trong phòng, nên $\mathbf x_1$ cũng nằm trong phòng, và vì thế $\mathbf x_2$ cũng vậy. Các phần không bao giờ rơi ra ngoài. Nếu có nhiều hơn hai phần, ta khử lần lượt từng phần. Trên mặt sàn của ta, $\mathbf u=(1;\ 0;\ 0)$ và $\mu_2=-1$ cho $T\mathbf u+\mathbf u=(1;\ 1;\ 0)$, chính là thanh tốt đầu tiên.

![Hình 5. Ba cặp máy và những chiếc tủ mà mỗi cặp dùng chung được.](figs/05-vi.svg)

Cần lưu ý về cặp thứ ba. Máy đẩy và máy kéo giãn có một đường thẳng chung, đường của $(1;\ 0)$, vậy mà chúng không giao hoán. Một đường thẳng chung thì chưa đủ. Cả một cơ sở gồm các vector riêng chung thì đủ.

## Con đường đã đi

![Hình 6. Những điều suy ra từ ST = TS.](figs/06-vi.svg)

Bà Dunmirra nghe cả hai bên, xem vết phấn, rồi cho làm một tấm biển đồng gắn lên tường giữa hai cỗ máy: *Thứ tự nào cũng được.* Thế là hết chuyện cãi nhau về cần gạt và tay quay. Chuyện ai được qua cửa trước để đi ăn tối thì kéo dài hơn, và bác thợ mộc đã gửi hóa đơn. Trong bữa ăn, Oliver cầm một lát bánh mì phết bơ, xoay một phần tư vòng rồi lật úp. Sau đó cậu làm lại với lát khác, nhưng lật trước rồi mới xoay. Cậu nhìn hai lát bánh hồi lâu. Chúng có nằm giống nhau không?

## Bí mật toán học

> Cho $S$ và $T$ là hai toán tử tuyến tính trên $V$ với $ST=TS$.
>
> **Những căn phòng.** $\ker S$, $\operatorname{im}S$ và mọi không gian riêng của $S$ đều bất biến dưới $T$.
>
> Bây giờ cho $1\le\dim V<\infty$, và giả sử đa thức đặc trưng của $S$ và của $T$ đều là tích các thừa số $x-\lambda$ trên $F$. Trên $\mathbb C$ điều này luôn đúng.
>
> **Một đường thẳng chung.** $S$ và $T$ có một vector riêng chung.
>
> **Một cờ chung.** Có một cơ sở mà trong đó ma trận của cả hai đều là tam giác trên.
>
> **Một cơ sở riêng chung.** Cho $S$ và $T$ là hai toán tử *chéo hóa được* trên một không gian hữu hạn chiều. Có một cơ sở gồm các vector riêng của cả hai khi và chỉ khi $ST=TS$.

$ST$ là tích: $T$ trước, $S$ sau. Khẳng định đầu tiên không cần điều kiện nào về số chiều hay về trường. Trong khẳng định cuối cùng, $ST=TS$ không phải là giả thiết, mà là một vế của "khi và chỉ khi". Tất cả vẫn đúng cho cả một họ toán tử, nếu hai toán tử nào trong họ cũng giao hoán với nhau. Điều này ta tạm tin, sách giáo khoa để lại thành một bài tập.

## Sổ tay của Alice

| Ý | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Giao hoán | Không vết phấn nào biết ai làm trước | Để được tùy ý chọn thứ tự |
| Không gian riêng là phòng | Tay quay giữ mặt sàn của cần gạt | Để nhờ $S$ mà tìm ra phòng của $T$ |
| Vector riêng chung | Tìm bên trong không gian riêng | Chiếc tủ đầu tiên cho hai cỗ máy |
| Cờ chung | Một bộ tủ lồng nhau | Hai tấm biển tam giác cùng lúc |
| Cơ sở riêng chung | Mỗi thanh chỉ bị nhân lên | Hai tấm biển đường chéo cùng lúc |
| Một đường chưa đủ | Máy đẩy và máy kéo giãn có chung $(1;\ 0)$ | Để khỏi kết luận sai |

## Thử nghĩ xem

1. Những tấm biển hai hàng nào giao hoán với máy kéo giãn, có hai hàng $1\ 0$ và $0\ 2$? Hãy dùng các không gian riêng của máy này.
2. Tấm biển có hai hàng $0\ 1$, $1\ 0$ và tấm biển có hai hàng $3\ 5$, $5\ 3$ giao hoán với nhau. Hãy tìm hai thanh hợp với cả hai, và bốn trị riêng.
3. Oliver nói: "Nếu $S$ và $T$ giao hoán thì mọi vector riêng của $S$ đều là vector riêng của $T$." Hãy tìm một phản ví dụ trong truyện này. Với vector riêng nào thì cậu nói đúng?

::: {.answers}
**Lời giải.** 1. Cỗ máy giao hoán phải giữ hai đường thẳng dọc theo $(1;\ 0)$ và $(0;\ 1)$. Vậy tấm biển có dạng đường chéo, với hai hàng $a\ 0$ và $0\ d$, và mọi tấm biển như thế đều giao hoán. 2. $(1;\ 1)$ và $(1;\ -1)$. Tấm thứ nhất có các trị riêng 1 và $-1$ ứng với hai thanh ấy, tấm thứ hai có 8 và $-2$. 3. $(1;\ 0;\ 0)$ là vector riêng của cần gạt nhưng không phải của tay quay. Cậu nói đúng nếu không gian riêng ấy của $S$ chỉ là một đường thẳng. Khi đó $T$ giữ đường thẳng này, và các vector khác $\mathbf 0$ trên đường đều là vector riêng của $T$.
:::

## Ghi chú lịch sử

**Một sĩ quan tìm ra từ.** François-Joseph Servois được phong linh mục ở Besançon, nhưng năm 1793 ông rời nhà thờ để nhập ngũ. Về sau ông dạy toán ở các trường pháo binh. Trong một bài viết năm 1814 về các toán tử, ông cần tên gọi cho hai tính chất, và ông đưa ra hai từ tiếng Pháp mà nay ta dịch là *giao hoán* và *phân phối*. Ông cũng nêu một cặp không giao hoán. Nhân với một số rồi lấy sin thì khác với lấy sin rồi mới nhân.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)"; J. J. O'Connor và E. F. Robertson, "François-Joseph Servois", MacTutor, Đại học St Andrews.*

**Những bảng số từ Göttingen.** Năm 1925, Werner Heisenberg tính toán với những đại lượng mà thứ tự nhân làm thay đổi kết quả. Ông không nghĩ rằng đó là ma trận. Max Born và Pascual Jordan ở Göttingen nhận ra điều ấy, và ba người cùng viết một bài báo, ra mắt năm 1926. Trong lý thuyết này, mỗi đại lượng đo được ứng với một toán tử, và hai đại lượng có thể cùng có giá trị chính xác trong cả một cơ sở gồm các trạng thái khi và chỉ khi hai toán tử của chúng giao hoán. Vị trí và động lượng của một hạt thì không như vậy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Werner Karl Heisenberg" và "Max Born", MacTutor, Đại học St Andrews.*
