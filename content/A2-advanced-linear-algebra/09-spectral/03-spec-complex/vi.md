---
title: Phôi tiện cứ đảo
form: 2
quote: "Tôi từng bị khuấy, bị nhấp, bị đánh đổ rồi bỏ quên, nhưng phải đến xưởng này mới có người đọc tôi."
by: "Cốc trà của bác thợ tiện, nói với hộp sữa"
---

Bác thợ tiện có một cuốn sổ ghi những thứ bị mất. Giữa dòng "một mũi khoan, cong" và dòng "một chiếc găng, tay trái" nay có thêm dòng mới: *nửa cốc trà, Oliver.*

Đầu đuôi là thế này. Bác thợ tiện không bao giờ nghe tiếng máy. Bác đặt cốc trà lên băng máy, cái bệ sắt dài bên dưới máy tiện, rồi nhìn vào trà. Nếu mặt trà phẳng như gương thì mọi sự ổn thỏa. Nếu nó gợn vòng thì phôi đang đảo, tức là quay lệch tâm, và bác tắt điện trước khi cỗ máy kịp đi dạo quanh xưởng.

## Hai cái phôi, bốn đường máy giữ nguyên

Phôi thứ nhất có dấu phấn, hình góc vuông nhỏ báo rằng nó "chuẩn tắc". Cỗ máy nào cũng có một máy bạn, với tấm biển đổi hàng thành cột và đổi $i$ thành $-i$. Dấu phấn nói rằng với cùng một cú đẩy, cỗ máy và máy bạn luôn cho hai câu trả lời dài bằng nhau. Mặt số của phôi này chỉ được cả những con số biết quay, tức số phức, và trên tấm biển là

$$A=\begin{pmatrix}2&i\\i&2\end{pmatrix}.$$

Alice đi tìm những đường thẳng mà nó giữ nguyên. Cú đẩy $(1,1)$ có câu trả lời $(2+i,\,2+i)$, tức $2+i$ lần cú đẩy. Cú đẩy $(1,-1)$ có câu trả lời $(2-i,\,-2+i)$, tức $2-i$ lần cú đẩy. Hai đường ấy vuông góc với nhau, nên bác thợ tiện đặt lên mỗi đường một thanh. Mặt trà phẳng lặng.

Phôi thứ hai không có dấu, và chính Oliver chọn nó. Đã thấy hai đường máy giữ nguyên rồi thì cần gì dấu, cậu bảo. Tấm biển là

$$W=\begin{pmatrix}1&1\\0&2\end{pmatrix}.$$

Nó đưa $(1,0)$ đến $(1,0)$ và $(1,1)$ đến $(2,2)$. Nó giữ nguyên hai đường, với hai số $1$ và $2$, và Oliver kẹp nó theo đúng hai đường ấy. Rồi cậu bật điện. Thoạt tiên mặt trà gợn một vòng, sau thành bảy vòng, sau nữa thì nửa cốc trà nằm trên giày Oliver.

![Hình 1. Cốc trà nhìn từ trên xuống. Bên trái là phôi có dấu, bên phải là phôi Oliver chọn.](figs/01-vi.svg)

"Nhưng cháu có đủ hai đường cơ mà!" Oliver kêu.

Bác thợ tiện gật đầu và ghi cốc trà vào sổ.

## Các thanh phải mang những gì

Alice muốn xem mỗi thanh phải mang bao nhiêu. Lấy cú đẩy $(0,1)$. Trên hai thanh của phôi thứ nhất, nó tách thành hai mảnh:

$$(0,1)=\left(\tfrac12,\tfrac12\right)+\left(-\tfrac12,\tfrac12\right).$$

Theo Pythagoras, mỗi mảnh có bình phương độ dài là $\frac14+\frac14=\frac12$. Cộng lại được $1$, mà bình phương độ dài của cú đẩy cũng là $1$. Còn trên hai thanh của Oliver, cũng cú đẩy ấy là

$$(0,1)=(1,1)-(1,0).$$

Hai mảnh có bình phương độ dài $2$ và $1$, cộng lại là $3$. Đưa vào một mà hai thanh phải gánh ba.

![Hình 2. Cùng một cú đẩy (0, 1), tách theo hai thanh của phôi thứ nhất và theo hai thanh của Oliver. Các con số là bình phương độ dài của từng mảnh.](figs/02-vi.svg)

| Cú đẩy | Bình phương độ dài của nó | Tổng bình phương các mảnh, thanh vuông góc | Tổng bình phương các mảnh, thanh của Oliver |
|---|---:|---:|---:|
| (0, 1) | 1 | 1 | 3 |
| (1, −1) | 2 | 2 | 6 |
| (2, 1) | 5 | 5 | 3 |

Nếu hai thanh vuông góc thì cú đẩy là cạnh huyền của tam giác vuông có hai cạnh góc vuông là hai mảnh, nên với cú đẩy nào hai tổng cũng bằng nhau. Trên hai thanh của Oliver, tổng khi thừa khi thiếu, và ở xưởng này phần chênh lệch chạy vào băng máy, rồi từ băng máy vào cốc trà. Cỗ máy nào kẹp trên hai thanh ấy cũng làm trà gợn vòng. Nhưng $W$ không giữ nguyên đường nào khác, nên Oliver có tìm nữa cũng không ra hai thanh tốt hơn.

Thế là cốc trà thử hai điều cùng một lúc. Nó chỉ phẳng khi các thanh vuông góc với nhau và cỗ máy giữ nguyên đường của từng thanh. Thiếu một trong hai điều là trà gợn vòng.

Phôi thứ nhất gặp may, hay phôi nào có dấu cũng phải có những thanh như thế?

## Ô góc trên đành bỏ trống

Ở truyện đầu, bác thợ tiện đã dựng được bộ gá trực chuẩn cho mọi cỗ máy, miễn là được dùng số phức. Thanh thứ nhất nằm trên một đường máy giữ nguyên, thanh thứ hai đặt vuông góc theo cây ê ke, máy có thích hay không cũng mặc. Khi ấy tấm biển là ma trận tam giác trên: bên dưới đường chéo chính là số $0$, bên trên thì có thể có gì đó.

Với $W$, các mặt số cũ đã là một bộ gá như vậy. Bây giờ hãy gõ cú đẩy $(1,0)$, tức thanh thứ nhất, vào $W$ và vào máy bạn:

$$W\,(1,0)=(1,0),\qquad W^{*}(1,0)=(1,1).$$

Cỗ máy trả lời bằng cột thứ nhất của tấm biển, còn máy bạn trả lời bằng hàng thứ nhất. (Nếu trong hàng có số phức thì máy bạn cho các số phức liên hợp của chúng, độ lớn vẫn thế.) Bình phương độ dài là $1$ và $1+1$. Số sau lớn hơn, và phần thêm ấy là do số $1$ ở ô góc trên.

Bây giờ hãy lấy một phôi có dấu, đặt nó lên bộ gá như thế, và gọi tấm biển là $\begin{pmatrix}a&t\\0&d\end{pmatrix}$. Gõ vào thanh thứ nhất thì cỗ máy cho $|a|^2$, máy bạn cho $|a|^2+|t|^2$. Nhưng dấu phấn nói rằng hai số ấy bằng nhau. Thế thì $|t|^2$ bằng $0$, và ô góc trên trống không. Thanh thứ hai không còn dựa vào thanh thứ nhất nữa, và chính nó cũng nằm trên một đường máy giữ nguyên.

![Hình 3. Ba mặt số. Cột thứ nhất chỉ có một số, mà hai độ dài bằng nhau, nên hàng thứ nhất cũng chỉ có một số. Rồi đến lượt cột và hàng thứ hai, cứ thế tiếp tục.](figs/03-vi.svg)

Với ba mặt số trở lên, cách làm vẫn vậy. Hàng thứ nhất chẳng có gì ngoài số đầu tiên. Khi ấy cột thứ hai chỉ còn một số, nên hàng thứ hai cũng chỉ còn một số, và ta cứ thế đi xuống đến thanh cuối cùng. Cuối cùng mọi số khác $0$ đều nằm trên đường chéo chính.

Còn chiều ngược lại? Nếu cỗ máy có một bộ gá như thế thì tấm biển theo bộ gá ấy chỉ có số trên đường chéo chính. Máy bạn có các số phức liên hợp ở đúng những chỗ đó, và theo thứ tự nào ta cũng được $|a|^2$, $|d|^2$ và cứ thế. Cỗ máy ấy chuẩn tắc. Dấu phấn và bộ gá tốt bao giờ cũng đi cùng nhau.

"Lần nào cháu cũng phải đo góc vuông ạ?" Alice hỏi. Không cần, nếu hai con số khác nhau. Giả sử một cỗ máy $T$ có dấu giữ nguyên đường của hai thanh $\mathbf u$ và $\mathbf v$, với hai số $\lambda$ và $\mu$. Truyện trước cho biết máy bạn cũng giữ nguyên hai đường ấy, với các số phức liên hợp. Trong cây thước, một cỗ máy được phép sang bên kia, và sang đó thì nó thành máy bạn:

$$\mu\langle\mathbf u,\mathbf v\rangle=\langle\mathbf u,T\mathbf v\rangle=\langle T^{*}\mathbf u,\mathbf v\rangle=\lambda\langle\mathbf u,\mathbf v\rangle.$$

(Cây thước lấy số phức liên hợp ở dãy thứ nhất, nên $\overline\lambda$ ra ngoài thành $\lambda$.) Khi $\mu$ và $\lambda$ khác nhau, hai đầu chỉ bằng nhau được nếu $\langle\mathbf u,\mathbf v\rangle=0$. Đó chính là góc vuông.

Giáo sư Abel gọi điều này là **định lý phổ**. Danh sách các trị riêng của một cỗ máy gọi là phổ của nó.

::: {.verse}
**Lời cốc trà**

| Hai đường máy giữ, tưởng xong,
| Trà kia đã gợn mấy vòng loang loang.
| Đẩy vào có một, phải mang
| Tới ba phần nặng, kềnh càng hai thanh.
| Đặt vuông góc lại cho lành,
| Bình phương các mảnh cộng thành một thôi.
| Vào sao, ra vậy, đủ rồi,
| Mặt trà phẳng lặng mà soi bóng mình.
:::

## Tách ra, kéo giãn, cộng lại

Bộ gá tốt thì được lợi gì? Bác thợ tiện lấy xuống một phôi có dấu, chỉ gồm số thực:

$$M=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

Các thanh của nó giống của phôi thứ nhất. Cú đẩy $(1,1)$ thành $(3,3)$, còn $(1,-1)$ giữ nguyên. Các số của nó là $3$ và $1$. Muốn tìm câu trả lời cho $(3,1)$, ta tách nó ra, kéo giãn mỗi mảnh theo số của mảnh ấy, rồi cộng lại:

$$(3,1)=(2,2)+(1,-1)\ \longrightarrow\ 3\cdot(2,2)+1\cdot(1,-1)=(7,5).$$

![Hình 4. Cú đẩy (3, 1) được tách thành (2, 2) và (1, −1). Mảnh thứ nhất dài gấp ba, mảnh thứ hai giữ nguyên, tổng là (7, 5).](figs/04-vi.svg)

"Chậm quá," Oliver bảo. "Dùng tấm biển thì tớ xong trong một dòng."

"Thế mười nhịp thì sao?" Alice hỏi.

Một nhịp là một lần dùng cỗ máy. Oliver nhân tấm biển đến khi cả mặt bàn trắng xóa phấn. Alice dùng hai mảnh. Cỗ máy không bao giờ trộn được chúng, vì mảnh nào ở yên trên đường của mảnh ấy. Sau mười nhịp, mảnh thứ nhất dài gấp $3^{10}=59\,049$ lần, mảnh thứ hai vẫn như cũ:

$$59\,049\cdot(2,2)+(1,-1)=(118\,099,\ 118\,097).$$

Và vì chỉ các con số là thay đổi, nhìn vào chúng ta biết ngay cỗ máy thuộc loại nào. Máy bạn có cùng những thanh ấy, với các số phức liên hợp. Cho nên một cỗ máy chuẩn tắc là tự liên hợp nếu số nào cũng bằng số phức liên hợp của chính nó, nghĩa là mọi số đều thực. Những loại khác trong truyện trước cũng có chỗ riêng.

| Loại máy chuẩn tắc | Mọi số của nó nằm ở đâu | Vì sao | Ví dụ |
|---|---|---|---|
| tự liên hợp | trên trục thực | $\overline\lambda=\lambda$ | $M$ với $3$ và $1$ |
| phản tự liên hợp | trên trục ảo, đường thẳng qua $0$ và $i$ | $\overline\lambda=-\lambda$ | $\begin{pmatrix}0&-2\\2&0\end{pmatrix}$ với $2i$ và $-2i$ |
| unita | trên đường tròn bán kính $1$ | $\overline\lambda\,\lambda=1$ | phép quay góc vuông với $i$ và $-i$ |

($\lambda$ là một trị riêng bất kỳ của máy.) Phôi thứ nhất có hai số $2+i$ và $2-i$. Chúng không nằm trên đường nào trong ba đường ấy, mà phôi vẫn chuẩn tắc.

![Hình 5. Mặt phẳng số phức với trị riêng của bốn cỗ máy chuẩn tắc. Dấu nằm ngoài cả ba đường là của cỗ máy không thuộc loại nào trong ba loại.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Vì sao dấu phấn là một lời bảo đảm.](figs/06-vi.svg)

Oliver đặt đôi giày lên lò sưởi. Bác thợ tiện rót cốc trà mới, rồi ghi tên định lý vào sổ, ngay sau dòng trà bị mất, vì chỗ ấy còn trống.

Rồi bác lấy trên giá phôi có dấu tiếp theo. Nó có ba mặt số, loại cũ, chỉ hiện được những con số thông thường. Bác tìm ba đường máy giữ nguyên, nhưng chỉ thấy một. Cỗ máy có dấu hẳn hoi. Mặt trà phẳng lặng. Thế hai đường kia ở đâu?

## Bí mật toán học

> **Định lý phổ trên trường số phức:** cho $T$ là toán tử trên một không gian tích vô hướng phức hữu hạn chiều. $T$ chuẩn tắc khi và chỉ khi có một cơ sở trực chuẩn gồm các vector riêng của $T$. Với ma trận: $A^{*}A=AA^{*}$ khi và chỉ khi $A=UDU^{*}$ với $U$ unita và $D$ là ma trận đường chéo.
>
> **Số khác nhau thì vuông góc:** các vector riêng của một toán tử chuẩn tắc ứng với các trị riêng khác nhau thì trực giao với nhau.
>
> **Phân tích phổ:** $T=\lambda_1P_1+\dots+\lambda_mP_m$, trong đó $\lambda_1,\dots,\lambda_m$ là các trị riêng khác nhau và $P_k$ là phép chiếu trực giao lên không gian riêng của $\lambda_k$. Khi ấy $p(T)=p(\lambda_1)P_1+\dots+p(\lambda_m)P_m$ với mọi đa thức $p$.
>
> **Trung bình:** nếu $T$ chuẩn tắc và $\|\mathbf v\|=1$ thì $\langle\mathbf v,T\mathbf v\rangle=\sum_k|c_k|^2\lambda_k$ với $\sum_k|c_k|^2=1$, trong đó $c_k$ là tọa độ của $\mathbf v$ theo một cơ sở trực chuẩn gồm các vector riêng.
>
> **Trường hợp thực:** một ma trận thực có cơ sở trực chuẩn gồm các vector riêng thực khi và chỉ khi nó đối xứng.

Cách đọc các ký hiệu: các cột của $U$ là các thanh, và $D$ có các trị riêng trên đường chéo chính. Từ mỗi vector, phép chiếu $P_k$ lấy ra phần nằm trong không gian riêng thứ $k$. Với $M$, hai phép chiếu có tấm biển là

$$P_1=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad P_2=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad M=3P_1+1P_2.$$

Chúng đưa $(3,1)$ đến hai mảnh $(2,2)$ và $(1,-1)$. Bình phương độ dài của hai mảnh là $8$ và $2$, cộng lại là $10$. Với cú đẩy $\frac1{\sqrt{10}}(3,1)$ dài $1$, trung bình là $\frac8{10}\cdot3+\frac2{10}\cdot1=2{,}6$, nằm giữa hai trị riêng. Trên trường số thực, định lý thứ nhất không còn đúng: phép quay góc vuông chuẩn tắc mà không có vector riêng thực nào. Với ma trận đối xứng, tức ma trận thực tự liên hợp, mọi trị riêng đều thực, nên các thanh thực là đủ (A1, Chương 12).

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Có đủ đường máy giữ nguyên vẫn chưa xong | Nửa cốc trà trên giày Oliver | Nhớ hỏi thêm về góc vuông |
| Pythagoras cho các mảnh | Cú đẩy 1 hóa thành 3 | Hiểu vì sao hai thanh xiên làm máy đảo |
| Ô góc trên trống không | Cột đầu và hàng đầu dài bằng nhau | Lý do của định lý phổ |
| Tách, kéo giãn, cộng | (3, 1) thành (7, 5) | Tính lũy thừa mà không nhân ma trận |
| Các số nằm ở đâu | Hai đường thẳng và một đường tròn | Biết máy chuẩn tắc thuộc loại nào |

## Thử nghĩ xem

1. Hãy tìm hai thanh cho $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ cùng hai con số. Hai thanh ấy có vuông góc không?
2. Một cỗ máy giữ nguyên hai đường vuông góc với nhau, với các số $3$ và $1$. Cho máy chạy năm nhịp rồi lấy kết quả trừ đi cú đẩy ban đầu. Cỗ máy gộp ấy có những số nào?
3. Đồng hồ đo chỉ số $\langle\mathbf v,T\mathbf v\rangle$ cho các cú đẩy dài $1$. Với $M$, số ấy không bao giờ vượt quá $3$. Với $W$, có trị riêng $1$ và $2$, hãy lấy $\mathbf v=\frac1{\sqrt5}(1,2)$. Đồng hồ chỉ bao nhiêu, và vì sao lại thế được?

::: {.answers}
**Lời giải.** 1. Cú đẩy $(1,i)$ có câu trả lời $(i,-1)=i\cdot(1,i)$, còn $(1,-i)$ trở về với hệ số $-i$. Cây thước lấy số phức liên hợp ở dãy thứ nhất, nên ta được $1\cdot1+(-i)(-i)=1-1=0$, tức là vuông góc. Cả hai dài $\sqrt2$, nên phải chia cho $\sqrt2$. 2. Các mảnh được nhân với $3^5-1=242$ và $1^5-1=0$. 3. $W(1,2)=(3,4)$, và $\frac15(1\cdot3+2\cdot4)=\frac{11}5=2{,}2$. Số này lớn hơn $2$. Với một máy chuẩn tắc, số chỉ của đồng hồ là trung bình của các trị riêng, vì bình phương các mảnh cộng lại bằng $1$. Trên hai thanh xiên thì các mảnh không như vậy.
:::

## Ghi chú lịch sử

**Vòng tròn nhỏ đúng chỗ.** Một cái bu lông vừa ở lò rèn ra phải được lấy tâm trước khi tiện, nghĩa là phải tìm ra trục của nó ở cả hai đầu. James Nasmyth, người kỹ sư từng chế tạo búa hơi nước, kể trong hồi ký rằng người ta vẫn làm việc ấy bằng cách thử rồi sai, sai rồi thử, vô cùng chán và tốn thì giờ. Năm 1836 ông làm một dụng cụ nhỏ. Bu lông nằm trên hai giá đỡ hình chữ V và được xoay nhẹ, tì vào một mũi thép, thế là mũi thép vạch một vòng tròn nhỏ quanh đúng tâm. Ông viết rằng từ đó cậu bé thợ nào cũng tìm được tâm. Trục là đường thẳng được giữ nguyên khi bu lông quay, và truyện sau sẽ đi tìm một đường như thế.

*Nguồn: James Nasmyth, "James Nasmyth, Engineer: An Autobiography", danh sách các phát minh, mục năm 1836. Project Gutenberg, văn bản số 476.*
