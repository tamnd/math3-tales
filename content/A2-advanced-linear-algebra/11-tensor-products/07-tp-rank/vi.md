---
title: Phép nhân thứ tám
form: 2
quote: "Đã sửa xong bảy bậc thang. Riêng bậc thứ tám, xin quý vị nhảy qua."
by: "Thông báo ở một cầu thang"
---

Chín giờ sáng, đồng xu quay về, kèm theo mẩu giấy: *Ông đánh rơi cái này.* Ông giữ quầy gửi trả lên lần nữa. Mười giờ, đồng xu lại nằm trên mặt quầy, và lần này văn phòng viết rằng sổ của họ không có cột nào dành cho tiền thừa trả lại. Thế là đồng xu ở yên đó, còn ông giữ quầy bắt đầu viết hóa đơn.

Việc phải làm là

$$\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5&6\\7&8\end{pmatrix}=\begin{pmatrix}19&22\\43&50\end{pmatrix}$$

và Oliver tính theo lối quen thuộc. Số đầu tiên là $1\cdot5+2\cdot7=19$, tốn hai phép nhân, và mỗi số trong ba số còn lại cũng tốn hai phép. Cả thảy tám phép. Cộng thì không mất tiền. Văn phòng trả mỗi phép nhân một xu, còn việc cộng đã có một cậu giúp việc ăn lương ngày lo.

"Thế thì hôm nay cậu ấy bận rồi," ông giữ quầy nói.

## Ba phép thay cho bốn

Trước hết, ông cho hai bạn xem mẹo này trên một bài nhỏ hơn: nhân $2+3t$ với $4+5t$. Mỗi phần bên trái gặp mỗi phần bên phải, và bảng các cặp có bốn ô: $2\cdot4=8$, $2\cdot5=10$, $3\cdot4=12$ và $3\cdot5=15$. Kết quả là $8+22t+15t^2$.

Alice nhìn số $22$. Số này là $10+12$, mà chẳng ai hỏi riêng số $10$ hay riêng số $12$. Người ta chỉ cần tổng. Tổng của cả bốn ô thì chỉ tốn một phép nhân, vì $(2+3)(4+5)=5\cdot9=45$. Lấy số ấy trừ đi hai ô ở góc là $8$ và $15$, hai số đằng nào cũng phải tính, ta còn lại $22$.

![Hình 1. Bốn ô, ba phép nhân. Tổng của cả bốn ô là một phép nhân, rồi trừ đi hai ô ở góc.](figs/01-vi.svg)

Như vậy $2\cdot4$, $3\cdot5$ và $5\cdot9$ là đủ. Ta bớt được một phép nhân, và trả bằng mấy phép cộng trừ. Mẹo này dùng được vì bài toán không hỏi từng ô, mà chỉ hỏi tổng của một số ô nhất định.

## Mười sáu ô

Với hai tấm biển, ta cũng phải nhìn cả bảng như thế. Tấm bên trái có bốn số $1,2,3,4$, tấm bên phải có $5,6,7,8$, nên có mười sáu cặp. Kết quả cần tám cặp trong số đó, cứ hai cặp cộng với nhau.

![Hình 2. Cả mười sáu tích. Tám tích cần dùng được tô màu, các ô cùng màu thì cộng lại.](figs/02-vi.svg)

Mỗi màu là một tờ phí như ở truyện 11.1, có số $1$ ở hai ô của mình và số $0$ ở các ô khác.

Một xu mua được gì? Văn phòng trả tiền cho một phép nhân hai số, mà mỗi số ấy có thể đã được cộng sẵn từ các số trên tấm biển của mình. Nhờ thế, một xu mua được cả một nhóm ô, chẳng hạn $(1+4)(5+8)=5+8+20+32$. Nói theo truyện 11.3, một xu mua được một bảng do một cặp duy nhất sinh ra, tức là một bảng có hạng $1$.

Câu hỏi bây giờ là có ghép được bốn tờ phí ấy từ ít hơn tám bảng như thế hay không. Chuyện này khó hơn trường hợp đa thức nhiều. Nhóm ô nào cũng kéo theo những ô chẳng ai cần, và phải có nhóm khác đến xóa chúng đi.

## Tờ hóa đơn

Ông giữ quầy đặt tờ giấy của mình lên mặt quầy.

| Dòng | Từ tấm bên trái | Từ tấm bên phải | Tích |
|:---:|:---:|:---:|:---:|
| 1 | $1+4=5$ | $5+8=13$ | $65$ |
| 2 | $3+4=7$ | $5$ | $35$ |
| 3 | $1$ | $6-8=-2$ | $-2$ |
| 4 | $4$ | $7-5=2$ | $8$ |
| 5 | $1+2=3$ | $8$ | $24$ |
| 6 | $3-1=2$ | $5+6=11$ | $22$ |
| 7 | $2-4=-2$ | $7+8=15$ | $-30$ |

"Có bảy dòng," Oliver nói, sau khi đã lật mặt sau tờ giấy để tìm dòng thứ tám. Dưới bảng là phần việc của cậu giúp việc:

$$\begin{gathered}65+8-24-30=19\qquad-2+24=22\\35+8=43\qquad65-35-2+22=50\end{gathered}$$

Cả bốn số đều đúng. Oliver nghĩ chắc ông giữ quầy gặp may với hai tấm biển này.

Nhưng tờ hóa đơn đúng với mọi tấm biển cỡ $2$. Hãy xét số $22$, ghép từ dòng 3 và dòng 5 của hóa đơn. Dòng 3 là $1\cdot(6-8)$. Dòng này đem về ô $1\cdot6$ mà ta cần, cùng với ô $1\cdot8$ mang dấu trừ mà ta không cần. Dòng 5 là $(1+2)\cdot8$, đem về $1\cdot8$ và $2\cdot8$. Hai ô $1\cdot8$ triệt tiêu nhau, còn lại $1\cdot6+2\cdot8$. Đó đúng là tổng tô màu, và ta chỉ dùng đến chỗ đứng của các số, không dùng đến chuyện chúng lớn hay nhỏ.

![Hình 3. Dòng 3 và dòng 5 của hóa đơn. Các hàng là của bốn số 1 đến 4 ở tấm bên trái, các cột là của bốn số 5 đến 8 ở tấm bên phải. Ô 1 · 8 xuất hiện một lần với dấu trừ, một lần với dấu cộng.](figs/03-vi.svg)

Tổng $19$ thì cần tới bốn dòng, và ở đó có nhiều ô phải triệt tiêu hơn hẳn. Alice cầm bút chì dò từng ô một.

![Hình 4. Tổng cho số 19, hàng và cột như ở Hình 3. Trong mọi ô mà bốn dòng đem về, chỉ còn lại hai ô.](figs/04-vi.svg)

Dò nốt hai tổng kia, ta có một chứng minh cho mọi tấm biển cỡ $2$. Còn làm sao tìm ra được một tờ hóa đơn như vậy thì ông giữ quầy không nói. Ông cũng không phải người tìm ra. Người công bố là Volker Strassen, năm 1969.

::: {.verse}
**Tiền lẻ**

| Tấm nhỏ thì chưa bõ.
| Tấm to, ta cắt dần:
| Mỗi lần chia bốn mảnh
| Lại bớt một phép nhân.
|
| Ông giữ quầy viết vội,
| Bảy dòng là vừa đầy.
| Cậu giúp việc cặm cụi
| Cộng, trừ đến mỏi tay.
:::

## Những tấm biển ghép từ tấm biển

Với tấm biển cỡ $2$ thì chẳng ai tính như thế này. Lối quen thuộc tốn $8$ phép nhân và $4$ phép cộng. Tờ hóa đơn tốn $7$ phép nhân và $18$ phép cộng trừ. Phải đến những tấm biển lớn hơn mới có lời.

Trong suốt quá trình triệt tiêu, không tích nào bị đổi thứ tự. Số của tấm bên trái luôn đứng bên trái. Vì vậy tờ hóa đơn đúng cả với những thứ mà thứ tự có ý nghĩa, tức là đúng cả với các tấm biển. Ta cắt được một tấm biển cỡ $4$ thành bốn mảnh cỡ $2$ rồi coi mỗi mảnh như một con số. Khi ấy tờ hóa đơn đòi $7$ phép nhân các mảnh. Mỗi phép như thế là nhân hai tấm biển cỡ $2$, mà việc này thì đã có tờ hóa đơn. Tổng cộng ta cần $7\cdot7=49$ phép nhân số, trong khi lối quen thuộc cần $8\cdot8=64$.

![Hình 5. Bên trái là một tấm biển cỡ 4 chia thành bốn mảnh. Bên phải, mỗi ô là một phép nhân số: lối quen thuộc cần 64 phép, tờ hóa đơn cần 49 phép.](figs/05-vi.svg)

| Cỡ | Số phép nhân, lối quen thuộc | Số phép nhân theo hóa đơn |
|:---:|---:|---:|
| $2$ | $8$ | $7$ |
| $4$ | $64$ | $49$ |
| $8$ | $512$ | $343$ |
| $1024$ | $1\,073\,741\,824$ | $282\,475\,249$ |

Ở dòng cuối, tấm biển được cắt mười lần, và $7^{10}$ chỉ nhỉnh hơn một phần tư của $8^{10}$. Thế còn bao nhiêu phép cộng kia? Cộng hai mảnh thì mỗi ô tốn một phép cộng. Nhân hai mảnh theo lối quen thuộc thì tốn nhiều bước hơn hẳn, và mảnh càng to, chênh lệch càng lớn. Vậy với những mảnh to, đổi một phép nhân lấy nhiều phép cộng là có lời.

Ta đếm thử ở cỡ $16$, cắt một lần thành các mảnh cỡ $8$, và tính một phép nhân ngang với một phép cộng. Nhân hai mảnh theo lối quen thuộc tốn $8\cdot64=512$ phép nhân và $7\cdot64=448$ phép cộng, tức là $960$ bước. Cộng hai mảnh tốn $64$ bước. Vậy tờ hóa đơn tốn $7\cdot960+18\cdot64=7872$ bước. Với cả hai tấm biển, lối quen thuộc tốn $16\cdot256=4096$ phép nhân và $15\cdot256=3840$ phép cộng, tổng cộng $7936$ bước. Ở cỡ $14$ tờ hóa đơn còn thua, nhưng từ $16$ trở lên thì cỡ chẵn nào cũng thắng. Trên một máy tính thật, việc lấy các con số ra nhanh hay chậm cũng có ảnh hưởng, nên ở đó ranh giới nằm ở chỗ khác.

## Có khi nào chỉ cần sáu?

Oliver muốn biết có thể gửi trả thêm một xu nữa không.

Mỗi dòng của tờ hóa đơn cần ba thứ: một đồng hồ đo tấm bên trái, một đồng hồ đo tấm bên phải, và một mẩu giấy ghi tích ấy đi về số nào trong bốn số của kết quả, với dấu gì. Ở dòng 3, đồng hồ thứ nhất chỉ số ở góc trên bên trái của tấm trái, ở đây là $1$. Đồng hồ thứ hai chỉ hiệu của số góc trên bên phải và số góc dưới bên phải của tấm phải, ở đây là $6-8$. Mẩu giấy ghi: cộng vào $22$, cộng vào $50$.

Cặp đôi nay thành bộ ba, giống hôm thứ Sáu có ba cái khay ở truyện 11.3, và cả bài toán là một cái hộp có $4\cdot4\cdot4=64$ ngăn. Mỗi ngăn ứng với một số của tấm trái, một số của tấm phải và một số của kết quả. Trong ngăn là số $1$ nếu kết quả ấy cần tích của hai số kia, và là số $0$ nếu không cần. Có cả thảy tám số $1$. Tờ hóa đơn dựng cái hộp này từ bảy bộ ba. Số bộ ba ít nhất đủ để dựng được gọi là hạng của cái hộp.

Với bảng phẳng, muốn tìm hạng ta chỉ cần khử các hàng. Với hộp thì chưa ai biết cách nào vừa nhanh vừa lúc nào cũng dùng được. Năm 1971, S. Winograd chứng minh rằng với tấm biển cỡ $2$, sáu phép nhân là không đủ. Ta thừa nhận điều này, không chứng minh. Với cỡ $3$, người ta biết một tờ hóa đơn có $23$ dòng thay cho $27$, nhưng đến nay chưa ai biết số ít nhất là bao nhiêu.

"Vậy đồng xu thứ hai ở lại với chúng ta," giáo sư Abel nói, rồi bỏ luôn đồng xu ấy vào ngăn kéo trước khi ai kịp gửi đi đâu.

## Con đường đã đi

![Hình 6. Con đường của truyện này.](figs/06-vi.svg)

Đồng xu thứ nhất vẫn nằm trên mặt quầy mà chẳng ai chịu nhận. Alice đặt đồng xu vào một ô trên tờ giấy kẻ ô của mình, bên cạnh một nắm hạt đậu và hai cái nắp lọ mứt. Với từng ấy thứ, ta tìm hiểu được gì về các cặp?

## Bí mật toán học

> Cho $A$ và $B$ là hai ma trận $2\times2$ có các phần tử $A_{ij}$ và $B_{ij}$ trong một vành. Vành này có thể không giao hoán, chẳng hạn là vành các ma trận vuông.
>
> **Bảy tích của Strassen:**
>
> $$\begin{gathered}M_1=(A_{11}+A_{22})(B_{11}+B_{22})\\M_2=(A_{21}+A_{22})B_{11}\qquad M_3=A_{11}(B_{12}-B_{22})\\M_4=A_{22}(B_{21}-B_{11})\qquad M_5=(A_{11}+A_{12})B_{22}\\M_6=(A_{21}-A_{11})(B_{11}+B_{12})\\M_7=(A_{12}-A_{22})(B_{21}+B_{22})\end{gathered}$$
>
> Khi đó $C=AB$ có các phần tử
>
> $$\begin{gathered}C_{11}=M_1+M_4-M_5+M_7\qquad C_{12}=M_3+M_5\\C_{21}=M_2+M_4\qquad C_{22}=M_1-M_2+M_3+M_6\end{gathered}$$
>
> **Hạng của một ánh xạ song tuyến tính:** với $U,V,W$ hữu hạn chiều trên một trường, hạng của ánh xạ song tuyến tính $\beta:U\times V\to W$ là số $r$ nhỏ nhất sao cho $\beta(a,b)=\sum_{k=1}^{r}u_k(a)\,v_k(b)\,w_k$ với mọi $a,b$, trong đó $u_k\in U^*$, $v_k\in V^*$ và $w_k\in W$. Đây là hạng của một tensor trong $U^*\otimes V^*\otimes W$.
>
> **Cỡ hai:** phép nhân ma trận $2\times2$ trên một trường có hạng đúng bằng $7$.
>
> **Ma trận lớn:** với $n=2^k$, phép đệ quy cần $7^k=n^{\log_2 7}$ phép nhân số, và $\log_2 7\approx2{,}807$. Kể cả các phép cộng thì tất cả là $O(n^{\log_2 7})$ phép tính. Cũng theo cách ấy, nếu nhân được hai ma trận $m\times m$ với $m\ge2$ bằng $r$ tích kiểu này thì nhân được hai ma trận $n\times n$ bằng $O(n^{\log_m r})$ phép tính.

Cách đọc các ký hiệu: $A_{21}$ là phần tử của $A$ ở hàng $2$, cột $1$. $U^*$ là không gian các đồng hồ đo trên $U$. $O(n^{c})$ nghĩa là không quá một số cố định nhân với $n^{c}$. Số mũ nhỏ nhất có thể được ký hiệu là $\omega$. Người ta biết $2\le\omega\le\log_2 7$ và còn có những chặn trên tốt hơn thế, nhưng đến cuối năm 2026 giá trị chính xác vẫn chưa ngã ngũ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chỉ cần các tổng | $22=45-8-15$ | Có thể bớt một phép nhân |
| Một phép nhân | Nhóm ô do một cặp sinh ra | Một xu mua được gì |
| Tờ hóa đơn | Ông giữ quầy viết bảy dòng, cậu giúp việc cộng | Tấm biển cỡ $2$ |
| Không đổi thứ tự | Bên trái vẫn ở bên trái | Con số có thể là cả một mảnh |
| Cắt rồi lại cắt | $49$ trên $64$ ô | Tấm biển lớn |
| Hạng của cái hộp | Hai đồng hồ và một mẩu giấy | Số phép nhân ít nhất |

## Thử nghĩ xem

1. Nhân $1+2t$ với $3+t$ bằng ba phép nhân.
2. Với tấm biển cỡ $16$, nếu cắt cho đến khi chỉ còn từng con số thì tờ hóa đơn cần bao nhiêu phép nhân số? Lối quen thuộc cần bao nhiêu?
3. Hãy điền tờ hóa đơn cho $\begin{pmatrix}1&1\\0&1\end{pmatrix}\begin{pmatrix}1&0\\1&1\end{pmatrix}$.

::: {.answers}
**Lời giải.** 1. $1\cdot3=3$, $2\cdot1=2$ và $(1+2)(3+1)=12$. Số ở giữa là $12-3-2=7$, vậy kết quả là $3+7t+2t^2$. 2. $16=2^4$, nên tờ hóa đơn cần $7^4=2401$, còn lối quen thuộc cần $16^3=4096$. 3. Bảy tích là $4$, $1$, $-1$, $0$, $2$, $-1$, $0$. Các tổng là $4+0-2+0=2$, $-1+2=1$, $1+0=1$ và $4-1-1-1=1$, vậy kết quả là $\begin{pmatrix}2&1\\1&1\end{pmatrix}$.
:::

## Ghi chú lịch sử

**Một chứng minh không chịu đến.** Volker Strassen công bố bảy tích ấy vào năm 1969. Bài báo của ông có nhan đề "Gaussian elimination is not optimal" (Phép khử Gauss không phải là tối ưu) và dài ba trang. Theo tạp chí Quanta, người ta kể rằng lúc đầu ông định chứng minh không thể nhân hai ma trận cỡ hai với ít hơn tám phép nhân. Ông tìm mãi không ra chứng minh, rồi một thời gian sau thì hiểu vì sao: bảy phép là đủ. Nhờ bảy tích ấy, ông còn chỉ ra rằng các hệ phương trình tuyến tính lớn giải được bằng ít phép tính hơn phép khử Gauss. Nhan đề bài báo nói về chính điều này.

*Nguồn: V. Strassen, "Gaussian elimination is not optimal", Numerische Mathematik 13 (1969), các trang 354 đến 356. K. Hartnett, Quanta Magazine, ngày 23 tháng 3 năm 2021.*

**Trò chơi một người.** Năm 2022, một nhóm do A. Fawzi đứng đầu biến việc tìm những tờ hóa đơn như thế thành một trò chơi dành cho một người. Trên bàn là cái hộp đầy số. Mỗi nước đi, người chơi lấy ra một bộ ba tùy ý, và thắng khi trong hộp chỉ còn toàn số 0. Càng ít nước đi, tờ hóa đơn càng ngắn. Một chương trình máy tính học trò này bằng cách tự chơi. Ở một số cỡ, chương trình tìm được những tờ hóa đơn ngắn hơn mọi tờ đã biết. Với tấm biển cỡ bốn mà các số chỉ là $0$ và $1$, với $1+1=0$, chương trình chỉ cần $47$ phép nhân, trong khi tờ hóa đơn của Strassen dùng hai lần thì cần $49$.

*Nguồn: A. Fawzi và các đồng tác giả, "Discovering faster matrix multiplication algorithms with reinforcement learning", Nature 610 (2022), các trang 47 đến 53.*
