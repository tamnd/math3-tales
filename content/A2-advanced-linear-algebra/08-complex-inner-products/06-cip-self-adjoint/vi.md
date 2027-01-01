---
title: Tấm biển có chữ i
form: 2
quote: "Tôi đứng trên tấm biển ấy hai lần, một lần là chính tôi, một lần trong gương. Thế mà đến kết quả thì chẳng ai nhắc đến tôi."
by: "Chữ i, nói với Oliver"
---

Oliver cược hẳn một cái bánh quy. Tấm biển nhặt được trong đống rơm ghi

$$A=\begin{pmatrix}2&1-i\\1+i&3\end{pmatrix},$$

và cậu bảo rằng cỗ máy có tấm biển như thế thì phải nhân các vector riêng, tức những mũi tên chỉ được nhân thêm một hệ số, với một số có chữ $i$. Không thì chữ $i$ chạy đi đâu? Alice không nói gì. Cô đặt cái bánh của mình cạnh cái bánh của cậu rồi cầm lấy viên phấn.

Cô tìm những số $\lambda$ sao cho $Av=\lambda v$ có nghiệm khác $0$. Muốn vậy, định thức của tấm biển có $2-\lambda$ và $3-\lambda$ trên đường chéo chính phải bằng $0$:

$$(2-\lambda)(3-\lambda)-(1-i)(1+i)=0.$$

Mà $(1-i)(1+i)=1+1=2$, thế là chữ $i$ biến mất. Còn lại $\lambda^2-5\lambda+4=0$, có nghiệm là $1$ và $4$. Oliver tính lại hai lần, lần thứ hai thử thẳng với các mũi tên. Mũi tên $(i-1,\ 1)$ đi vào thế nào thì đi ra thế ấy. Mũi tên $(1-i,\ 2)$ đi ra thành $(4-4i,\ 8)$, dài gấp bốn. Còn giữa hai mũi tên này, cây thước chỉ

$$\overline{(i-1)}\,(1-i)+1\cdot2=(-1-i)(1-i)+2=-2+2=0.$$

Vậy là ra hai số thực, lại được khuyến mãi thêm một góc vuông. Cái bánh của Oliver đổi chủ. Nhưng đây là may mắn, hay tấm biển đã biết trước điều gì?

![Hình 1. Hai vector riêng của A. Một mũi tên đi ra y nguyên, mũi tên kia dài gấp bốn. Không kim nào bị quay. Mũi tên thứ hai được vẽ một nửa để mọi mặt số có cùng tỉ lệ.](figs/01-vi.svg)

## Một dòng thôi

Tấm biển này có một tính chất mà ta đã thấy ở cuối câu chuyện 8.5: lật rồi soi gương, nó vẫn như cũ. Vậy cỗ máy là máy bạn của chính nó, $A^*=A$. Một cỗ máy như thế có thể đổi bên ở cây thước mà không ai hay biết:

$$\langle Au,v\rangle=\langle u,Av\rangle\qquad\text{với mọi }u\text{ và }v.$$

Alice đặt cùng một mũi tên vào cả hai bên và đọc số $\langle v,Av\rangle$. Đổi hai bên của cây thước cho nhau thì con số bị soi gương, như trong câu chuyện 8.1. Và đây là dòng duy nhất ta cần:

$$\overline{\langle v,Av\rangle}=\langle Av,v\rangle=\langle v,Av\rangle.$$

Số nào là ảnh trong gương của chính nó thì là số thực. Với mọi mũi tên $v$, dù chứa bao nhiêu chữ $i$ đi nữa, cây thước vẫn chỉ một số thực giữa $v$ và $Av$. Nếu $v$ là một vector riêng, $Av=\lambda v$, thì thước chỉ $\lambda\lVert v\rVert^2$. Số này thực, $\lVert v\rVert^2$ cũng thực và khác $0$, vậy $\lambda$ là số thực. Cả vụ cược nằm gọn trong đó.

| Mũi tên $v$ | $\langle v,Av\rangle$ | $\lVert v\rVert^2$ | Số thứ nhất chia số thứ hai |
|---|---|---|---|
| $(1,0)$ | $2$ | $1$ | $2$ |
| $(1,1)$ hoặc $(1,i)$ | $7$ | $2$ | $3{,}5$ |
| $(1,-1)$ | $3$ | $2$ | $1{,}5$ |
| $(i-1,\ 1)$ | $3$ | $3$ | $1$ |
| $(1-i,\ 2)$ | $24$ | $6$ | $4$ |

Góc vuông cũng chỉ cần một dòng. Cho $Au=\lambda u$ và $Av=\mu v$ với $\lambda\ne\mu$. Đặt $A$ ở bên trái thì thước chỉ $\lambda\langle u,v\rangle$ (hệ số là số thực nên gương không làm gì được nó), đặt $A$ ở bên phải thì thước chỉ $\mu\langle u,v\rangle$. Hai lần đo cho cùng một số, nên $\langle u,v\rangle$ buộc phải bằng $0$.

Còn vì sao cột cuối cùng cứ nằm trong khoảng từ $1$ đến $4$? Hãy cắt hai vector riêng cho dài đúng $1$ và lấy chúng làm hai thanh đo $f_1$ và $f_2$. Nếu $v=af_1+bf_2$ thì thước chỉ $1\cdot|a|^2+4\cdot|b|^2$. Chia cho $|a|^2+|b|^2$, ta được một trung bình của $1$ và $4$, mà trung bình thì không bao giờ vượt ra ngoài hai đầu.

![Hình 2. Các số ở cột cuối của bảng. Hai vector riêng cho hai đầu mút.](figs/02-vi.svg)

::: {.verse}
**Cái bánh quy**

| Chữ i nằm giữa tấm này,
| Tớ đem bánh cược: ra ngay chữ i.
| Đem nhân với ảnh, còn chi?
| Số hai ở lại, i đi mất rồi.
|
| Lần sau, trước lúc cược chơi,
| Lật qua đường chéo, rồi soi thử gương.
| Nếu còn y hệt như thường,
| Trị riêng đều thực, đừng vương vấn gì.
:::

## Phải có chiếc gương

Oliver muốn lấy lại cái bánh, ít nhất là một nửa. Cậu vẽ một tấm biển khác, lật qua đường chéo chính cũng vẫn như cũ:

$$\begin{pmatrix}1&i\\i&1\end{pmatrix}.$$

Nhưng nó đưa $(1,1)$ thành $(1+i)(1,1)$ và đưa $(1,-1)$ thành $(1-i)(1,-1)$. Chữ $i$ của cậu đây rồi! Chỉ lật thôi thì chưa đủ. Gấp tấm biển theo đường chéo chính, hai số chạm vào nhau phải là ảnh trong gương của nhau. Các số nằm ngay trên đường chéo thì chạm vào chính mình, nên chúng phải là số thực.

![Hình 3. Các trị riêng của hai tấm biển. Các số của A nằm trên đường thẳng các số thực, các số của tấm biển Oliver vẽ thì không.](figs/03-vi.svg)

Cỗ máy có $A^*=A$ được gọi là **toán tử tự liên hợp**, và tấm biển của nó theo các thanh đo được gọi là **ma trận Hermite**. Nếu trên tấm biển chỉ có số thực thì chẳng có gì để soi gương, và đó là ma trận đối xứng như ở tập A1.

## Từ con số trở lại cỗ máy

Nếu một cỗ máy là máy bạn của chính nó thì giữa $v$ và mũi tên đi ra, thước luôn chỉ số thực. Điều ngược lại có đúng không? Hãy lấy phép quay mặt phẳng một phần tư vòng. Mũi tên đi ra luôn vuông góc với mũi tên đi vào, nên thước luôn chỉ $0$, mà số $0$ thì thực quá rồi còn gì. Thế nhưng tấm biển của nó,

$$\begin{pmatrix}0&-1\\1&0\end{pmatrix},$$

lại không đối xứng. Vậy câu trả lời là không, chừng nào ta chỉ có các mũi tên với số thực.

Trên bàn đo của ta thì có nhiều mũi tên hơn. Phép quay ấy đưa $(1,i)$ thành $(-i,1)$, và thước chỉ $-i-i=-2i$. Vậy chỉ một mũi tên có chữ $i$ đã đủ để phát hiện ra cỗ máy này. Có phải lúc nào cũng có một mũi tên như thế không?

Ở câu chuyện 8.2, hệ số $p$ lần lượt là $1,i,-1,-i$, và từ một tổng dài chỉ còn lại một số hạng. Ta làm đúng như vậy, lần này có thêm $T$ ở bên phải. Với hai mũi tên $u$, $w$ và với $x=pu+w$, cây thước cho

$$\begin{aligned}p\,\langle x,Tx\rangle&=p\,\bigl(\langle u,Tu\rangle+\langle w,Tw\rangle\bigr)\\&\quad+p\,\bar p\,\langle u,Tw\rangle+p\,p\,\langle w,Tu\rangle.\end{aligned}$$

Đây đúng là các hệ số trong bảng ở câu chuyện 8.2. Cộng theo bốn giá trị của $p$ thì được $0$, $4$ và $0$. Vậy bốn số $\langle x,Tx\rangle$ là đủ để tính $4\langle u,Tw\rangle$.

Cũng với $x$ ấy thì máy bạn cho số nào? Nó đổi bên, rồi ta đổi chỗ hai bên cho nhau:

$$\langle x,T^*x\rangle=\langle Tx,x\rangle=\overline{\langle x,Tx\rangle}.$$

Nếu $\langle x,Tx\rangle$ là số thực với mọi $x$ thì soi gương không làm nó thay đổi. Khi đó $T^*$ và $T$ cho cùng bốn số, nên $\langle u,T^*w\rangle=\langle u,Tw\rangle$ với mọi $u$ và $w$. Điều này có nghĩa là $T^*=T$. Vậy câu trả lời là có, nếu các mũi tên được phép chứa chữ $i$, và hệ số $p=i$ cần đến điều đó.

![Hình 4. Phép quay một phần tư vòng. Với các mũi tên thực, thước luôn chỉ 0. Với mũi tên (1, i), thước chỉ −2i. Ở bên trái, nét liền là mũi tên đi vào, nét đứt là mũi tên đi ra.](figs/04-vi.svg)

## Cuốn từ điển

Đến đây Alice bắt đầu ngờ ngợ một điều, và cô ghi nó thành một bảng.

| Số $z$ | Cỗ máy $T$ |
|---|---|
| ảnh trong gương $\bar z$ | máy bạn $T^*$ |
| số thực, $\bar z=z$ | tự liên hợp, $T^*=T$ |
| số thực nhân với $i$, $\bar z=-z$ | $T^*=-T$ |
| độ lớn $1$, $\bar zz=1$ | unita, $T^*T=I$ |
| $z=x+iy$ với $x,y$ thực | $T=A+iB$ với $A,B$ tự liên hợp |

Dòng cuối đúng với mọi cỗ máy. Chỉ cần lấy $A=\frac12(T+T^*)$ và $B=\frac1{2i}(T-T^*)$, giống như khi tìm $x$ và $y$ từ $z$ và $\bar z$. Chẳng hạn, một cỗ máy $T$ tách ra như sau:

$$\begin{pmatrix}1+i&2\\0&2-i\end{pmatrix}=\begin{pmatrix}1&1\\1&2\end{pmatrix}+i\begin{pmatrix}1&-i\\i&-1\end{pmatrix}.$$

Với một mũi tên $v$ dài $1$, số $\langle v,Tv\rangle$ bằng $\langle v,Av\rangle+i\langle v,Bv\rangle$, và cả hai phần đều là số thực. Như ở Hình 2, mỗi phần là một trung bình của các trị riêng. Các trị riêng của $A$ này vào khoảng $0{,}38$ và $2{,}62$, của $B$ vào khoảng $-1{,}41$ và $1{,}41$. Vậy mọi số ấy đều nằm trong hình chữ nhật có các đầu mút này.

![Hình 5. Mỗi chấm là số đo giữa v và Tv của một mũi tên v dài 1. Không chấm nào ra khỏi hình chữ nhật của A và B. Các trị riêng của T cũng được đánh dấu.](figs/05-vi.svg)

Cuốn từ điển không dịch được mọi thứ. Trong một tích, các số đổi chỗ cho nhau được, các cỗ máy thì không. Chẳng hạn, các trị riêng của $T$ nói chung không phải là tổng của trị riêng của $A$ và trị riêng của $iB$.

Vật lý cũng dùng những cỗ máy này. Trong cơ học lượng tử, lý thuyết về những vật nhỏ nhất, mỗi trạng thái được mô tả bằng một mũi tên $v$ dài $1$ với các số phức, còn mỗi đại lượng đo được thì ứng với một cỗ máy tự liên hợp $A$. Khi đó $\langle v,Av\rangle$ là trung bình của rất nhiều lần đo. Đây là một định luật vật lý, ta không chứng minh ở đây. Nhưng trung bình của các lần đo thì phải là số thực, và bây giờ bạn đã biết vì sao cỗ máy này luôn cho ra số thực.

## Con đường đã đi

![Hình 6. Từ một cái bánh quy thua cược đến một cuốn từ điển.](figs/06-vi.svg)

Oliver không được ăn cái bánh nào, Alice ăn cả hai, còn bác thợ làm thước thì gắn tấm biển lên một cỗ máy riêng.

::: {.verse}
**Cuốn từ điển**

| Gạch ngang dành cho số,
| Dấu sao dành cho máy.
| Số nào gạch chẳng đổi
| Thì không còn i đấy.
|
| Máy nào sao chẳng đổi,
| Trên biển cứ có i,
| Trị riêng vẫn là thực,
| Không vướng một chút gì.
:::

Chiều tối, đường ống phía trên bàn đo bắt đầu gõ: bốn tiếng, tiếng sau to hơn tiếng trước một chút, rồi lặp lại từ đầu. "Lúc nào cũng cái tiếng ồn ấy," bác thợ làm thước nói, "mà bác chưa bao giờ thấy trong nó có gì." Có thể tháo rời một tiếng ồn bằng những thanh đo biết quay không?

## Bí mật toán học

> **Toán tử tự liên hợp.** Toán tử $T$ trên một không gian vector phức hữu hạn chiều có tích vô hướng Hermite được gọi là tự liên hợp nếu $T^*=T$, tức là nếu $\langle Tu,v\rangle=\langle u,Tv\rangle$ với mọi $u$ và $v$. Trong một cơ sở trực chuẩn, điều này có nghĩa là $a_{jk}=\overline{a_{kj}}$ với ma trận của nó, và ma trận ấy được gọi là ma trận Hermite.
>
> **Số thực.** Nếu $T$ tự liên hợp thì $\langle v,Tv\rangle$ là số thực với mọi $v$, mọi trị riêng đều là số thực, và các vector riêng ứng với hai trị riêng khác nhau thì trực giao.
>
> **Chiều ngược lại, trên trường số phức.** Nếu $\langle v,Tv\rangle$ là số thực với mọi $v$ thì $T$ tự liên hợp.
>
> **Hai phần.** Mọi toán tử đều viết được thành $T=A+iB$ với đúng một cặp toán tử tự liên hợp, $A=\frac12(T+T^*)$ và $B=\frac1{2i}(T-T^*)$.

$a_{jk}$ là số ở hàng $j$, cột $k$. Chỉ có đúng một cặp như thế, vì từ $T=A+iB$ suy ra $T^*=A-iB$, và từ hai đẳng thức này ta tìm lại được $A$ và $B$. Toán tử có $T^*=-T$ được gọi là phản tự liên hợp. Nó bằng $i$ nhân với một toán tử tự liên hợp, nên các trị riêng của nó là số thực nhân với $i$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tự liên hợp, $T^*=T$ | Đổi bên ở cây thước mà không ai hay biết | Những cỗ máy cư xử như số thực |
| Ma trận Hermite | Gấp tấm biển theo đường chéo: hai số chạm nhau là ảnh gương của nhau | Nhận ra ngay từ tấm biển |
| Trị riêng thực | $\langle v,Tv\rangle$ là ảnh gương của chính nó | Biết trước kết quả không có chữ $i$ |
| Từ $1$ đến $4$ | Trung bình của các trị riêng | Chặn hai đầu cho $\langle v,Tv\rangle$ |
| $T=A+iB$ | Phần thực và phần ảo của một cỗ máy | Đưa câu hỏi về các máy tự liên hợp |

## Thử nghĩ xem

1. Trong hai tấm biển sau, tấm nào là ma trận Hermite?

   $$\begin{pmatrix}1&i\\-i&0\end{pmatrix},\qquad\begin{pmatrix}i&1\\1&i\end{pmatrix}$$

2. Tìm các trị riêng của tấm biển có hai hàng $(1,\ -2i)$ và $(2i,\ 1)$.
3. Cho $A$ và $B$ tự liên hợp. Khi nào thì $AB$ cũng tự liên hợp?

::: {.answers}
**Lời giải.** 1. Tấm thứ nhất: $0$ và $1$ là số thực, còn $i$ chạm vào ảnh trong gương của nó là $-i$. Tấm thứ hai thì không, vì trên đường chéo chính có số $i$. 2. $(1-\lambda)^2-(-2i)(2i)=(1-\lambda)^2-4=0$, nên $\lambda=3$ và $\lambda=-1$, với các vector riêng $(1,i)$ và $(1,-i)$. 3. $(AB)^*=B^*A^*=BA$, theo quy tắc đảo thứ tự ở câu chuyện 8.4. Vậy $AB$ tự liên hợp khi và chỉ khi $AB=BA$.
:::

## Ghi chú lịch sử

**Các hành tinh và chữ i.** Quỹ đạo của các hành tinh thay đổi rất chậm, và phương trình mô tả những thay đổi ấy chỉ có nghiệm thực. Cauchy là người đầu tiên chứng minh điều này một cách tổng quát. Năm 1855, Charles Hermite công bố một nhận xét: có thể đặt các số phức vào bảng số của phương trình, miễn là hai số nằm đối diện nhau thì liên hợp với nhau. Định thức vẫn là số thực, *quoique composé d'éléments imaginaires*, dù được ghép từ những phần tử ảo, và mọi nghiệm vẫn là số thực. Với định thức, ông cũng chỉ cần một dòng. Hãy viết $-i$ thay cho $i$ ở khắp nơi: làm thế là đổi chỗ hàng và cột, mà định thức thì không hề nhận ra.

*Nguồn: Charles Hermite, "Remarque sur un théorème de M. Cauchy", Comptes rendus 41 (1855), trang 181, in trong: Œuvres, tập I, trang 479.*

**Tên gọi.** Cụm từ *Hermitian matrix* (ma trận Hermite) xuất hiện trong một bài báo của Arthur Cayley năm 1866. Nhưng ông dùng nó cho một loại ma trận khác, lấy từ một công trình khác của Hermite.

*Nguồn: Jeff Miller và cộng sự, "Earliest Known Uses of Some of the Words of Mathematics (H)", MacTutor History of Mathematics Archive.*
