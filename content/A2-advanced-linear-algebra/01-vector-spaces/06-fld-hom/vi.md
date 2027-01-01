---
title: Những cỗ máy xếp trên kệ
form: 2
quote: "Tôi có ngã đâu. Tôi đang đếm máy, và cái này tới sớm hơn dự tính."
by: "Giáo sư Abel, từ dưới sàn lối đi"
---

Máy móc thì có cộng với nhau được không? Sau cánh cửa kêu ù ù có rất nhiều máy, trên kệ cũng có mà trên bàn thợ cũng có, cái to nhất cũng chỉ bằng cái hộp đựng bánh mì. Mỗi máy có một cái phễu hai miệng ở trên và ba ngăn kéo nhỏ ở dưới. Bỏ hai con số vào hai miệng, máy ù ù một lúc, rồi ba ngăn kéo thò ra, mỗi ngăn có một con số.

Alice lấy hai máy trên bàn thợ và gọi chúng là $S$ và $T$. Cô bỏ cặp số $(1,2)$ vào $S$, ba ngăn kéo cho 1, 4, 6. Cô bỏ đúng cặp ấy vào $T$, ba ngăn kéo cho 2, 1 và $-1$. Sau lưng mỗi máy có gắn một tấm biển, là một bảng số ba hàng hai cột:

$$S=\begin{pmatrix}1&0\\2&1\\0&3\end{pmatrix},\qquad T=\begin{pmatrix}0&1\\1&0\\1&-1\end{pmatrix}$$

Cột thứ nhất là câu trả lời cho $(1,0)$, cột thứ hai là câu trả lời cho $(0,1)$. Các máy này đều tuyến tính như ở tập A1: bỏ một tổng vào thì ra tổng của các câu trả lời, bỏ một bội vào thì ra đúng bội ấy. Vậy câu trả lời cho $(1,2)$ là cột thứ nhất cộng hai lần cột thứ hai, và ba ngăn kéo nói đúng.

![Hình 1. Kệ của các máy nhỏ. Năm cỗ máy đã được xếp gọn. Cỗ máy thứ sáu đứng ngoài lối đi.](figs/01-vi.svg)

Ông Forsolk không thấy yên tâm với chiếc kệ này. Bộ số thì gộp được, công thức cũng gộp được, nhưng máy đâu phải thứ để gom thành đống. Máy thì phải *làm* việc. Cộng việc này với việc kia nghĩa là sao? Thế mà có khách đã đặt "gộp hai cái này lại". Phòng khi chuyện ấy được phép, ông cũng đã nghĩ sẵn con số cho cánh cửa. Máy nuốt vào cặp số, thế là 2, và nhả ra bộ ba số, thế là 3. Ông bèn lấy phấn viết một số 5 nho nhỏ lên cửa.

Máy có cộng được không, và nếu được thì có phải là 5 không?

## Một cặp số, hai cỗ máy

Alice đặt $S$ và $T$ cạnh nhau. Cặp số nào tới, cô cũng đưa cho cả hai máy. Rồi cô dồn các ngăn kéo lại, ngăn một với ngăn một, ngăn hai với ngăn hai, ngăn ba với ngăn ba: $(1,4,6)+(2,1,-1)=(3,5,5)$. Cuối cùng cô úp một cái thùng lên cả hai máy, chỉ chừa hai cái miệng và ba ngăn kéo. Nhìn từ ngoài vào thì đó là một cỗ máy.

![Hình 2. Cùng một cặp số đi vào cả hai máy, và hai câu trả lời được cộng lại. Ai chỉ thấy cái thùng thì thấy một cỗ máy, đó là S + T.](figs/02-vi.svg)

Cỗ máy ấy là $S+T$. Còn $3S$ là cỗ máy làm đúng việc của $S$, rồi nhân mỗi ngăn kéo với 3. Viết bằng ký hiệu, với mỗi cặp số $v$ và mỗi số $c$:

$$(S+T)v=Sv+Tv,\qquad (cS)v=c(Sv)$$

Cỗ máy dưới cái thùng có còn tuyến tính không? Bỏ $u+v$ vào thì ra $Su+Sv$ và $Tu+Tv$, rồi cộng cả lại, mà trong một tổng thì đổi chỗ được. Vậy kết quả giống hệt khi bỏ riêng $u$, bỏ riêng $v$ rồi mới cộng. Với bội cũng thế. Còn tấm biển của $S+T$ là tổng của hai tấm biển, cộng từng chỗ một, vì hai cột của tấm biển vẫn là câu trả lời cho $(1,0)$ và cho $(0,1)$.

| Cặp số | $S$ | $T$ | $S+T$ |
|---|---|---|---|
| $(1,0)$ | $(1,2,0)$ | $(0,1,1)$ | $(1,3,1)$ |
| $(0,1)$ | $(0,1,3)$ | $(1,0,-1)$ | $(1,1,2)$ |
| $(1,2)$ | $(1,4,6)$ | $(2,1,-1)$ | $(3,5,5)$ |

Giờ đến lượt dò tám điều luật, và Oliver lãnh phần đọc. Lần này xong rất nhanh. Hai cỗ máy bằng nhau khi chúng trả lời giống nhau với mọi cặp số. Câu trả lời là bộ ba số, mà các bộ số thì đã theo tám điều luật từ truyện 1.2. Vậy $(S+T)v=Sv+Tv=Tv+Sv=(T+S)v$, và điều thứ nhất đúng cho máy vì đã đúng cho bộ ba số. Bảy điều còn lại cũng làm như vậy. Với điều 5, ta xét $2(S+T)$: khi gặp $v$, máy này trả lời $2(Sv+Tv)=2Sv+2Tv$, mà đó cũng là câu trả lời của $2S+2T$. Có cả cỗ máy $\mathbf 0$ nữa. Máy này cũng ù ù như các máy khác, chỉ có điều ba ngăn kéo lúc nào cũng là 0, 0, 0. Ông Forsolk đã gửi đi sửa bốn lần.

Vậy các máy tuyến tính đi từ không gian $V$ đến không gian $W$ cũng chính là những vector, nằm trên một kệ riêng. Không gian này được gọi là $\operatorname{Hom}(V,W)$. Ba chữ cái ấy viết tắt từ "homomorphism", tiếng Việt là đồng cấu, tức là ánh xạ giữ nguyên phép cộng và phép nhân với số.

## Hai câu trả lời quyết định tất cả

Trên bàn thợ có một tờ đơn mà suốt ba tuần chưa ai làm nổi. Khách muốn một cỗ máy chỉ có một ngăn kéo. Gặp $(1,0)$ máy phải trả lời 2, gặp $(0,1)$ phải trả lời 5, còn gặp $(1,1)$ thì phải trả lời 6.

::: {.verse}
**Đơn gửi xưởng thợ**

| Đơn rằng: cái trước ra hai,
| Cái sau năm nhé, ai sai phải đền.
| Gộp vào phải sáu mới nên.
| Ba tuần búa gõ vang rền thâu đêm.
|
| Giũa bao bánh, uốn tôn mềm,
| Dầu lau từng khớp, vặn thêm từng vành.
| Hai bên gộp lại, hỏi nhanh:
| Vẫn ra số bảy, rành rành chẳng sai.
:::

Yêu cầu thứ ba là thừa. Vì $(1,1)=(1,0)+(0,1)$ nên một cỗ máy tuyến tính không được chọn nữa, mà phải trả lời $2+5$. Với mọi cặp số khác cũng vậy: gặp $(3,2)$ máy trả lời $3\cdot2+2\cdot5=16$, dù có ai hỏi hay không.

![Hình 3. Hai câu trả lời được chọn, là 2 và 5. Mọi câu trả lời khác đều suy ra từ đó. Ở (1, 1) là số 7.](figs/03-vi.svg)

Nhưng hai yêu cầu đầu thì tự do. Thay cho 2 và 5, khách đặt hai số nào cũng được, và số nào cũng có máy. Điều này đúng với mỗi cơ sở $v_1,\dots,v_n$ của mỗi không gian $V$. Hãy chọn trong $W$ những câu trả lời $w_1,\dots,w_n$ tùy thích. Mỗi $v$ là tổ hợp $a_1v_1+\dots+a_nv_n$ theo đúng một cách, nên câu trả lời chỉ có thể là $a_1w_1+\dots+a_nw_n$. Và quy tắc ấy đúng là cho một cỗ máy tuyến tính, vì khi cộng hai vector thì các hệ số cũng cộng theo. Vậy **một cỗ máy tuyến tính chỉ cần biết câu trả lời trên một cơ sở, và những câu trả lời ấy chọn thế nào cũng được**.

## Cái máy ngoài lối đi

Giờ đến con số trên cửa. Ông Forsolk đã bày sẵn một cơ sở lên kệ. Đó là một hàng máy nhỏ, trên tấm biển của mỗi máy chỉ có một số 1, còn lại toàn số 0. Ông xếp lên kệ năm cái, đúng như $2+3$ đòi hỏi. Còn thừa một cái cùng loại, cái thứ sáu. Theo sổ thì không có chỗ cho máy này, nên máy phải đứng ngoài lối đi, và đến giờ thì ai cũng đã vấp vào đó mà ngã, riêng giáo sư thì hai lần.

Oliver xoa ống chân. "Sáu cái," cậu nói. "Mỗi chỗ trên tấm biển một cái." Alice vốn đã quen với những con số của Oliver, nên cô bắt đầu tìm xem cậu sai ở đâu. Tìm khá lâu mà chẳng thấy, vì có sai đâu, nhưng nhờ thế cô tìm ra lý do.

![Hình 4. Sáu máy nhỏ và tấm biển của chúng. Đường màu cam cho biết miệng nào nối với ngăn kéo nào. Cái ở góc dưới bên phải là cái ngoài lối đi.](figs/04-vi.svg)

Máy nhỏ $E_{ij}$ lấy con số ở miệng $j$ và đặt vào ngăn kéo $i$. Miệng kia thì máy mặc kệ, còn các ngăn kéo khác cứ để 0. Nếu đem pha sáu máy ấy, với những lượng bất kỳ, thì mỗi lượng nằm riêng một chỗ trên tấm biển. Vậy tấm biển nào cũng pha được, và chỉ theo đúng một cách: các lượng chính là các số ghi trên biển. Chẳng hạn,

$$S=1E_{11}+2E_{21}+1E_{22}+3E_{32}.$$

Thiếu cái máy ngoài lối đi, tức là $E_{32}$, thì không xong. Năm máy kia pha thế nào đi nữa, con số ở miệng thứ hai cũng không bao giờ tới được ngăn kéo thứ ba, mà $S$ lại cần ba lần $E_{32}$. Vậy sáu máy là một cơ sở, và 5 thì chưa đủ.

Nhưng vì sao lại là nhân mà không phải cộng? Một cỗ máy được xác định bởi câu trả lời cho 2 phần tử của một cơ sở của $V$, và mỗi câu trả lời cần 3 con số. Hai câu trả lời, mỗi câu ba con số:

$$\dim\operatorname{Hom}(V,W)=\dim V\cdot\dim W=2\cdot3=6$$

Số 5 kia cũng không hẳn vô lý. Con số ấy thuộc về một kệ khác, nơi mỗi tờ phiếu ghi liền nhau một cặp số *và* một bộ ba số. Nhưng cỗ máy không phải là một cặp số đứng cạnh một bộ ba số. Miệng nào cũng góp phần vào từng ngăn kéo.

Chỗ nào có hai micro và ba chiếc loa là có một cỗ máy như thế đặt trên bàn, với sáu cái núm. Ca sĩ hát vào micro 1, người thổi trumpet đứng trước micro 2. Núm ở hàng $i$, cột $j$ quyết định loa $i$ phát micro $j$ to đến mức nào. Dân âm thanh gọi đây là bàn trộn ma trận. Ai chỉ vặn một núm lên 1 thì được một máy nhỏ $E_{ij}$, còn mọi cách chỉnh khác đều pha được từ sáu cách ấy.

![Hình 5. Cỗ máy S dưới dạng bàn trộn ma trận. Loa 3 nhận phần trumpet gấp ba loa 2, còn phần ca sĩ thì không nhận gì.](figs/05-vi.svg)

Cỗ máy mà câu trả lời nằm trong cùng không gian với thứ bỏ vào, chẳng hạn bỏ vào cặp số thì ra cặp số, gọi là một **toán tử** trên không gian ấy. Trên đồng hồ hai giờ, mỗi núm chỉ có hai nấc là 0 và 1. Ở đó một toán tử trên các cặp số có $2\cdot2=4$ núm, nên có đúng $2^4=16$ toán tử.

## Máy nhỏ không đủ dùng

Giáo sư vừa vấp cỗ máy thứ sáu, lại ngã thêm lần nữa. Ông cứ ngồi luôn dưới sàn mà hỏi: nếu cơ sở của $V$ kéo dài vô tận thì sao? Hãy lấy những cỗ máy nuốt vào một công thức và chỉ có một ngăn kéo. Một cơ sở của kệ công thức là $1,x,x^2,x^3$ và cứ thế, và với mỗi lũy thừa ấy máy muốn trả lời gì cũng được. Vậy mỗi dãy số vô tận là một cỗ máy, và mỗi cỗ máy là một dãy số vô tận.

| Cỗ máy | $1$ | $x$ | $x^2$ | $x^3$ | cứ thế |
|---|---|---|---|---|---|
| máy nhỏ $E_2$ | 0 | 0 | 1 | 0 | toàn số 0 |
| thay $x$ bằng 0 | 1 | 0 | 0 | 0 | toàn số 0 |
| thay $x$ bằng 1 | 1 | 1 | 1 | 1 | toàn số 1 |
| độ dốc của đồ thị tại $x=1$ | 0 | 1 | 2 | 3 | 4, 5, 6, ... |

Máy nhỏ $E_k$ trả lời 1 khi gặp $x^k$ và trả lời 0 khi gặp mọi lũy thừa khác. Mỗi lọ trên kệ có một máy như thế. Nhưng từ hữu hạn máy nhỏ chỉ pha được những dãy mà từ một chỗ nào đó trở đi toàn số 0. Thay $x$ bằng 1 có lẽ là việc đơn giản nhất làm được với một công thức, vậy mà ngay cỗ máy ấy đã không pha được. Oliver nhận ra dãy 1, 1, 1 và cứ thế. Cậu từng khuân 43 cái lọ vì dãy ấy.

![Hình 6. Cỗ máy "thay x bằng 1" trả lời 1 với mỗi lũy thừa. Máy nào pha từ các máy nhỏ thì từ một chỗ nào đó trở đi chỉ trả lời 0.](figs/06-vi.svg)

Vậy khi cơ sở của $V$ vô hạn thì các máy nhỏ không còn là một cơ sở nữa, và cách đếm bằng phép nhân ở trên không dùng được.

## Con đường đã đi

![Hình 7. Con đường của truyện này. Cỗ máy thứ sáu giờ đã nằm trên kệ.](figs/07-vi.svg)

::: {.verse}
**Số 6 trên cửa**

| Mỗi máy nhỏ một việc:
| Một số vào, một ra.
| Phễu kia có hai miệng,
| Ngăn kéo thì có ba.
|
| Thêm bớt từng máy nhỏ,
| Vặn ít hay vặn nhiều,
| Máy nào mà chẳng có?
| Sáu máy, chỉ bấy nhiêu.
:::

Oliver được tự tay sơn số 6 lên cửa, và cậu sơn rất thong thả. Trên đường về, cậu đi ngang một cánh cửa mà buổi sáng cậu đã đi qua. Buổi sáng ở đó treo tấm thẻ ghi số 2. Giờ thì là số 1, mà có ai khuân thứ gì ra đâu. Chẳng lẽ một không gian lại co lại trong giờ ăn trưa?

## Bí mật toán học

> Cho $V$ và $W$ là các không gian vector trên cùng một trường $F$.
>
> **Ánh xạ tuyến tính:** ánh xạ $T\colon V\to W$ thỏa mãn $T(u+v)=Tu+Tv$ và $T(cv)=c(Tv)$.
>
> **Toán tử** trên $V$: ánh xạ tuyến tính $T\colon V\to V$.
>
> **Không gian $\operatorname{Hom}(V,W)$:** tập mọi ánh xạ tuyến tính từ $V$ đến $W$, với $(S+T)v=Sv+Tv$ và $(cT)v=c(Tv)$. Đây là một không gian vector trên $F$.
>
> **Định lý.** Nếu $v_1,\dots,v_n$ là một cơ sở của $V$ và $w_1,\dots,w_n$ là những vector bất kỳ của $W$ thì có đúng một ánh xạ tuyến tính $T$ sao cho $Tv_j=w_j$ với mọi $j$. Với cơ sở vô hạn cũng vậy, mỗi phần tử ứng với một $w$.
>
> **Số chiều:** nếu $V$ và $W$ hữu hạn chiều thì $\dim\operatorname{Hom}(V,W)=\dim V\cdot\dim W$. Nếu $w_1,\dots,w_m$ là một cơ sở của $W$ thì các ánh xạ $E_{ij}$ là một cơ sở, trong đó $E_{ij}v_j=w_i$ và $E_{ij}v_k=\mathbf 0$ với $k\ne j$.
>
> **Cẩn thận:** $\operatorname{Hom}(F[x],F)$ là một bản sao của không gian mọi dãy số vô tận, và ở đó các ánh xạ trả lời 1 với đúng một lũy thừa và 0 với mọi lũy thừa khác không làm thành một cơ sở.

Cách đọc các ký hiệu: $T\colon V\to W$ cho biết máy lấy đồ từ đâu và đặt kết quả vào đâu. Trong $E_{ij}$, số đầu là hàng, nơi kết quả đi ra, số sau là cột, nơi con số đi vào. $F[x]$ là không gian mọi đa thức, trong nhà kho gọi là công thức.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $S+T$ | Hai cỗ máy dưới một cái thùng | Tính với máy như tính với bộ số |
| $\operatorname{Hom}(V,W)$ | Chiếc kệ kêu ù ù | Coi mọi máy từ $V$ đến $W$ là một không gian |
| Tự do trên một cơ sở | Đặt 2 và 5 thì được, đặt thêm 6 thì không | Dựng một cỗ máy từ vài câu trả lời |
| $E_{ij}$ | Một miệng, một ngăn kéo | Tháo một cỗ máy ra thành các số trên biển |
| $\dim V\cdot\dim W$ | Sáu núm cho hai micro và ba loa | Biết một cỗ máy cần bao nhiêu con số |

## Thử nghĩ xem

1. Một cỗ máy tuyến tính có một ngăn kéo trả lời 3 khi gặp $(1,1)$ và trả lời 1 khi gặp $(1,-1)$. Với số thông thường, có cỗ máy nào như thế không, và khi gặp $(1,0)$, gặp $(0,1)$ thì máy trả lời gì?
2. Trong 16 toán tử trên các cặp số của đồng hồ hai giờ, có bao nhiêu toán tử gỡ lại được, tức là khả nghịch?
3. Mặt số 7 và 8 của Số Tám chạy theo toán tử $T=\begin{pmatrix}0&-1\\1&-1\end{pmatrix}$. Gọi $I$ là toán tử không làm thay đổi gì. Vì sao $I,T,T^2,T^3,T^4$ phải phụ thuộc tuyến tính? Hãy chỉ ra rằng ngay $I+T+T^2$ đã bằng $\mathbf 0$.

::: {.answers}
**Lời giải.** 1. Có. $(1,1)$ và $(1,-1)$ là một cơ sở, nên hai câu trả lời chọn thế nào cũng được. Vì $(1,0)$ là một nửa của tổng hai vector ấy nên câu trả lời là $\tfrac12(3+1)=2$. Vì $(0,1)$ là một nửa của hiệu nên câu trả lời là $\tfrac12(3-1)=1$. 2. Một toán tử gỡ lại được khi hai cột là một cơ sở. Cột thứ nhất có 3 cách chọn, trừ $(0,0)$ ra. Cột thứ hai không được là $(0,0)$ và không được trùng cột thứ nhất, còn 2 cách. Vậy có $3\cdot2=6$ toán tử. 3. Các toán tử trên các cặp số là một không gian bốn chiều, vì $2\cdot2=4$, nên năm vector trong đó không bao giờ độc lập tuyến tính. Ta có $T^2=\begin{pmatrix}-1&1\\-1&0\end{pmatrix}$, và khi cộng thêm $T$ và $I$ thì chỗ nào cũng thành 0.
:::

## Ghi chú lịch sử

**Một chữ cái thay cho cả một bảng.** Năm 1867, Edmond Laguerre viết cho Charles Hermite một lá thư về cách tính với các hệ tuyến tính. Ông lấy bảng hệ số của một hệ như thế và thay cả bảng bằng một chữ cái in hoa duy nhất. Rồi ông nói rõ cách cộng, trừ và nhân những chữ cái ấy. Ông muốn đưa về một mối những thứ trước đó trông rất khác nhau, như số phức và các quaternion của Hamilton. Khi viết $S+T$ cho hai bảng, mỗi bảng sáu con số, ta đang làm đúng việc ghi trong lá thư này.

**Xin đừng vẽ hình.** Olga Taussky-Todd sinh ở Áo. Từ năm 1943 đến 1946, bà nghiên cứu lý thuyết bay tại Phòng thí nghiệm Vật lý Quốc gia ở gần London. Theo lời bà, ở đó bà học được rất nhiều về lý thuyết ma trận, và về sau bà nổi tiếng nhất ở ngành này. Bà có những ý kiến chắc nịch về cách viết toán. Một học trò kể lại rằng bà không cho vẽ hình. Còn cỡ của một ma trận thì phải viết "n-by-n", có chữ hẳn hoi ở giữa chứ không dùng dấu nhân, và đến nay ông cùng các học trò của ông vẫn viết như vậy. Truyện này đã phạm điều thứ nhất bảy lần.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Abstract linear spaces" và "Olga Taussky-Todd", MacTutor, University of St Andrews.*
