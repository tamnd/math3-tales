---
title: Vuông góc trước đã
form: 2
quote: "Tôi cũng vẽ được hình tròn chứ, có điều chẳng ai vì thế mà dành riêng cho tôi một cái đinh."
by: "Cây ê ke, nói với cái com pa"
---

Phía trên chiếc máy tiện có treo một ngọn đèn, một cây ê ke và một câu nói. Cây ê ke bằng thép, hai cánh vuông góc với nhau, được ở riêng một cái đinh, trang trọng như ảnh cụ cố ở nhà người khác. Câu nói thì viết bằng phấn lên tường: *Vuông góc trước đã.* Tay áo thợ quệt mờ thì lại có người viết lại, bao nhiêu lượt đến nỗi mảng tường chỗ ấy đã lõm xuống.

Dưới ngọn đèn, bác thợ tiện đang ăn bánh mì. Đây là xưởng tiện của Xưởng Tối. Trên các giá là phôi, những khối kim loại vừa ở lò đúc sang, xám xịt và xù xì như khoai tây. Mỗi phôi là một cỗ máy nhỏ. Muốn tiện thứ gì thì phải gá, nghĩa là kẹp nó cho chắc lên máy, mà trên bàn bác lại có một phôi chỉ tìm được đúng một chỗ để kẹp. Bác đã ngồi nhìn nó cả tiếng đồng hồ, và bây giờ bác bắt đầu nhìn sang Oliver.

## Đường thẳng máy giữ nguyên

Cỗ máy có hai mặt số và một tấm biển đồng:

$$A=\begin{pmatrix}1&1\\-1&3\end{pmatrix}$$

Gõ vào cỗ máy như thế là cho nó một cú đẩy, tức một dãy gồm hai số, rồi đọc câu trả lời trên mặt số. Cột thứ nhất của tấm biển là câu trả lời cho cú đẩy $(1,0)$, cột thứ hai là câu trả lời cho $(0,1)$. Mọi cú đẩy khác đều ghép từ hai cú ấy, nên câu trả lời cũng ghép theo. Chẳng hạn $(2,1)$ là hai lần cú thứ nhất cộng một lần cú thứ hai, nên câu trả lời là $2\cdot(1,-1)+(1,3)=(3,1)$.

Bác thợ tiện kẹp phôi giữa các thanh. Một **thanh** là một cú đẩy được ai đó chọn ra để làm mốc đo. Có hai mặt số thì cần hai thanh khác phương, khi ấy cú đẩy nào cũng ghép được từ một số lần thanh thứ nhất và một số lần thanh thứ hai. Hai thanh như thế là một cơ sở, còn ở xưởng tiện người ta gọi đó là một **bộ gá**. Bộ gá do người chọn, ai chọn dở thì người nấy chịu.

Thanh tốt nhất là thanh nằm trên một đường thẳng **máy giữ nguyên** (đường bất biến): cú đẩy nằm trên đường ấy thì câu trả lời cũng nằm trên đường ấy. Ở đó, cú đẩy chỉ dài ra, ngắn lại hoặc quay ngược đầu, và cả cỗ máy thu gọn thành một con số. Cú đẩy như thế là vector riêng, con số ấy là trị riêng. Nếu tìm được hai đường như vậy thì chỉ việc đặt lên mỗi đường một thanh là xong.

Oliver tin chắc máy nào có hai mặt số cũng có hai đường như vậy, cứ tìm cho kỹ là thấy. Cậu cởi áo khoác và bắt đầu gõ.

| Cú đẩy | Câu trả lời | Mũi tên ra sao |
|---|---|---|
| (1, 0) | (1, −1) | lệch sang phải |
| (0, 1) | (1, 3) | lệch sang phải |
| (2, 1) | (3, 1) | lệch sang phải |
| (1, 2) | (3, 5) | lệch sang phải |
| (1, −1) | (0, −4) | lệch sang phải |
| (1, 1) | (2, 2) | giữ nguyên phương, dài gấp đôi |

![Hình 1. Tám cú đẩy (xanh) và hướng của tám câu trả lời (cam). Mũi tên chỉ cho biết hướng, không cho biết độ dài. Sáu câu trả lời lệch sang phải. Trên đường nét đứt, cú đẩy và câu trả lời trùng phương.](figs/01-vi.svg)

Đến trưa cậu có một đường, đường của $(1,1)$, và một vết phồng ở tay. Alice thì hỏi thẳng tấm biển. Cú đẩy $(x,y)$ có câu trả lời $(x+y,\,-x+3y)$. Nếu máy giữ nguyên đường ấy thì câu trả lời phải cùng tỉ lệ với cú đẩy, tức là $(x+y)\,y=(-x+3y)\,x$. Chuyển hết sang một vế, ta được

$$x^2-2xy+y^2=(x-y)^2=0.$$

Bình phương chỉ bằng $0$ khi $x=y$. Thế là máy chỉ giữ nguyên một đường, gõ bao lâu cũng không ra đường thứ hai.

## Hai thanh đứng sát nhau quá

Dù vậy Oliver không về tay không. Cú đẩy $(99,100)$ có câu trả lời $(199,201)$, gần như vẫn phương cũ. Cậu kẹp cỗ máy giữa $(1,1)$ và $(99,100)$ rồi lùi lại ngắm. Hai thanh đứng sát nhau đến nỗi bác thợ tiện tưởng là một, bèn treo mũ lên đó.

Chúng vẫn là một cơ sở. Nhưng hãy xem chúng làm gì với cú đẩy bé nhỏ $(0,1)$. Muốn có nó, phải lấy thanh thứ hai một lần và thanh thứ nhất $-99$ lần:

$$(0,1)=(99,100)-99\cdot(1,1)$$

Một cú đẩy dài $1$ bị tách thành hai mảnh, mảnh nào cũng dài chừng $140$, và chúng gần như triệt tiêu nhau. Chỉ cần đọc nhầm một mảnh đi một phần trăm là cái sai đã lớn hơn cả cú đẩy.

![Hình 2. Bên trái: hai thanh của Oliver, vẽ dài bằng nhau. Bên phải: thanh thứ nhất, và thanh thứ hai được đặt theo cây ê ke.](figs/02-vi.svg)

"Đẹp đấy," bác thợ tiện nói. "Bây giờ cho bác xin lại cái mũ." Bác lấy cây ê ke trên đinh xuống, áp một cánh dọc theo $(1,1)$ và đặt thanh thứ hai vào đúng cánh kia. Đó là phương của $(-1,1)$. Rồi bác cắt cả hai thanh cho dài đúng $1$. Theo Pythagoras, thanh $(1,1)$ dài $\sqrt2$, nên phải chia:

$$\mathbf q_1=\tfrac1{\sqrt2}(1,1),\qquad \mathbf q_2=\tfrac1{\sqrt2}(-1,1).$$

Bộ gá như thế gọi là **trực chuẩn**: các thanh vuông góc với nhau từng đôi một và thanh nào cũng dài $1$. Với bộ gá ấy, không mảnh nào của cú đẩy dài hơn chính cú đẩy, vì cú đẩy là cạnh huyền của một tam giác vuông.

Có điều máy không giữ nguyên đường của thanh thứ hai. Oliver nói ngay điều đó ra.

## Tấm biển cho hai thanh mới

Muốn biết máy làm gì với thanh thứ hai, chỉ cần gõ một cái. Cú đẩy $(-1,1)$ có câu trả lời $(0,4)$. Hãy đọc câu trả lời ấy theo hai thanh mới. Nó gồm cả hai, mỗi thanh hai lần:

$$(0,4)=2\cdot(1,1)+2\cdot(-1,1).$$

Hệ số $\frac1{\sqrt2}$ có ở cả hai vế nên không ảnh hưởng gì. Ai chỉ biết hai thanh mới sẽ viết cho chính cỗ máy ấy một tấm biển khác:

$$T=\begin{pmatrix}2&2\\0&2\end{pmatrix}$$

![Hình 3. Câu trả lời (0, 4) cho cú đẩy (−1, 1) gồm hai bước theo thanh thứ nhất và hai bước theo thanh thứ hai.](figs/03-vi.svg)

Cột thứ nhất bảo: thanh thứ nhất dài gấp đôi. Cột thứ hai bảo: thanh thứ hai dài gấp đôi, lại kéo theo hai lần thanh thứ nhất. Có số $0$ ở ô góc dưới là nhờ đường máy giữ nguyên. Tấm biển có toàn số $0$ bên dưới đường chéo chính gọi là **ma trận tam giác trên**, và với nó ta có thể tính ngược từ dưới lên. Giả sử câu trả lời đọc được là $(4,2)$, và có người hỏi cú đẩy là gì. Hàng cuối bảo hai lần số thứ hai là $2$, nên số ấy là $1$. Rồi hàng trên bảo hai lần số thứ nhất cộng $2$ là $4$, nên số thứ nhất cũng là $1$.

Alice thử tấm biển mới với cú đẩy $(0,1)$. Cú đẩy này là $\frac12(1,1)+\frac12(-1,1)$. Thanh dài $1$ chỉ bằng $\frac1{\sqrt2}$ của $(1,1)$ nên phải lấy nhiều hơn, và số đo theo $\mathbf q_1$ và $\mathbf q_2$ đều là $\frac{\sqrt2}2$, chừng $0{,}71$. Tấm biển $T$ biến hai số ấy thành $2\sqrt2$ và $\sqrt2$, chừng $2{,}83$ và $1{,}41$. Trên mặt số cũ, đó là

$$2\sqrt2\,\mathbf q_1+\sqrt2\,\mathbf q_2=2\cdot(1,1)+1\cdot(-1,1)=(1,3),$$

đúng như mặt số đã chỉ hồi sáng.

![Hình 4. Hai lối đi đến cùng một câu trả lời. Lối trên dùng tấm biển cũ, lối dưới đi vòng qua các số đo theo hai thanh mới, làm tròn đến hai chữ số.](figs/04-vi.svg)

Lối dưới trong Hình 4 viết được thành một dòng. Xếp các thanh thành các cột của một ma trận $Q$. Khi ấy $Q$ đưa ta từ số đo theo các thanh về mặt số cũ.

Lối ngược lại là $Q^{*}$, toán tử liên hợp của $Q$. (Với số thực, $Q^{*}$ là $Q$ đổi hàng thành cột.) Mỗi số trong $Q^{*}\mathbf v$ là tích vô hướng của một thanh với $\mathbf v$. Các thanh dài $1$ và vuông góc với nhau thì tích ấy chính là số đo. Ghép lại, ta được

$$A=Q\,T\,Q^{*}$$

và ta đọc từ phải sang: đo theo các thanh, dùng tấm biển đơn giản, trở về mặt số.

## Đặt một thanh, bớt một mặt số

"Hai mặt số thì chỉ là mẹo thôi," Oliver bảo. "Cái tiếp theo có ba cơ."

Bác thợ tiện ra giá lấy một cái có ba mặt số. Bác tìm một đường thẳng máy giữ nguyên và đặt lên đó thanh thứ nhất. Mọi thứ vuông góc với thanh này làm thành một không gian con chỉ còn hai chiều. Máy không nhất thiết giữ nguyên không gian ấy, vì các câu trả lời có thể ngả về phía thanh thứ nhất. Bác ghi độ ngả đó vào hàng trên cùng, như số $2$ ở ô góc trên của $T$, rồi không nhìn đến nữa. Phần còn lại là một cỗ máy nhỏ hơn trên không gian hai chiều, và với nó bác lại làm từ đầu. Thế nên thanh thứ hai nằm trên một đường mà cỗ máy nhỏ giữ nguyên. Cỗ máy lớn thì không nhất thiết: ở đó, thanh thứ hai còn có thể dựa vào thanh thứ nhất.

![Hình 5. Ba mặt số. Đặt xong mỗi thanh, phần còn lại là một cỗ máy nhỏ hơn. Dấu sao là một số tùy ý.](figs/05-vi.svg)

Cứ thế, có bao nhiêu mặt số cũng được, miễn là hữu hạn. Mỗi thanh lấy đi một chiều, và sau thanh cuối cùng thì chẳng còn gì. Trên tấm biển làm xong, mọi ô bên dưới đường chéo chính đều bằng $0$.

Trên đường chéo là các trị riêng, mỗi trị riêng có mặt đúng bằng số lần nó là nghiệm của đa thức đặc trưng. Đa thức ấy là định thức của $\lambda I-T$, và dùng bộ gá nào nó cũng không đổi. Với tấm biển tam giác, định thức là tích các số trên đường chéo, ở đây là $(\lambda-2)(\lambda-2)$. Vì thế số $2$ đứng đó hai lần, dù chỉ có một đường thẳng dành cho nó.

::: {.verse}
**Lời bác thợ tiện**

| Tìm đường máy giữ trước tiên,
| Đặt thanh thứ nhất nằm yên một bề.
| Ê ke dựng tiếp thanh kề,
| Máy không giữ nó, chẳng hề phải lo.
| Thanh sau muốn dựa cứ cho,
| Thanh đầu đứng vững, chẳng mò sang đâu.
| Số 0 góc dưới đứng chầu,
| Tính từ hàng cuối, lên đầu là xong.
:::

Còn một câu hỏi bỏ ngỏ: có phải lúc nào cũng có đường thẳng đầu tiên không? Hãy lấy phép quay một phần tư vòng, đưa $(1,0)$ đến $(0,1)$ và $(0,1)$ đến $(-1,0)$. Nó quay mọi mũi tên đi một góc vuông, nên với số thực nó chẳng giữ nguyên đường nào, và bác thợ tiện không có chỗ mà bắt đầu. Với những con số biết quay, tức là số phức, thì có. Bản thân $i$ đã là một phép quay góc vuông, vì $i\cdot i=-1$. Cú đẩy $(1,-i)$ có câu trả lời $(i,1)$, bằng đúng $i$ lần cú đẩy. Cú đẩy $(1,i)$ thì trở về với hệ số $-i$.

Hai cú đẩy ấy có vuông góc không? Với dãy số phức, tích vô hướng của Chương 8 lấy số phức liên hợp ở dãy thứ nhất, nên $-i$ thành $i$. Ta được $1\cdot1+i\cdot i=0$, đúng là vuông góc.

| Phép quay góc vuông | Đường máy giữ nguyên | Tấm biển trên bộ gá trực chuẩn tốt nhất |
|---|---|---|
| với số thực | không có | vẫn là $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ |
| với số phức | đường của $(1,-i)$ và của $(1,i)$ | $\begin{pmatrix}i&0\\0&-i\end{pmatrix}$ |

Trên trường số phức, đa thức nào cũng có nghiệm. Đa thức đặc trưng cũng vậy, và nghiệm ấy cho ta đường thẳng đầu tiên, dù cỗ máy là gì đi nữa. (Đa thức nào cũng có nghiệm phức: đó là định lý cơ bản của đại số. Ở đây ta tạm tin, tập A3 sau này sẽ chứng minh.)

Còn nếu một ma trận thực có mọi trị riêng đều là số thực, như hai số $2$ của chúng ta, thì chỉ dùng số thực cũng đủ. Đa thức của cả cỗ máy bằng $\lambda-\lambda_1$ nhân với đa thức của cỗ máy nhỏ. Thế nên cỗ máy nhỏ cũng chỉ có trị riêng thực, và lần nào cũng có một đường thực để đặt thanh.

## Số 2 không chịu đi

Oliver vẫn chưa ưng số $2$ ở ô góc trên. Ô góc dưới đã thành $0$ được, cậu nghĩ, thì chỉ cần xoay hai thanh thêm chút nữa là dẹp nốt ô góc kia. Cậu xoay vài độ rồi đọc lại tấm biển. Số $2$ nhỏ đi thật. Nhưng ở ô góc dưới bây giờ lại có một thứ.

| Thanh thứ nhất dọc theo | Tấm biển | Tổng bình phương của bốn số |
|---|---|---:|
| (1, 0) | $\begin{pmatrix}1&1\\-1&3\end{pmatrix}$ | 1 + 1 + 1 + 9 = 12 |
| (3, 4) | $\begin{pmatrix}2{,}28&1{,}96\\-0{,}04&1{,}72\end{pmatrix}$ | 5,20 + 3,84 + 0,00 + 2,96 = 12,00 |
| (1, 1) | $\begin{pmatrix}2&2\\0&2\end{pmatrix}$ | 4 + 4 + 0 + 4 = 12 |

Tổng ở cột cuối không đổi. Lý do là thế này. Tổng bình phương các số trong một cột chính là bình phương độ dài của cột ấy, mà $Q^{*}$ thì giữ nguyên mọi độ dài, nên $Q^{*}A$ có cùng tổng với $A$. Với $Q$ ở bên kia cũng vậy, chỉ cần xét các hàng. Thành ra tấm biển mới, tức là $Q^{*}AQ$, có đúng tổng của $A$.

![Hình 6. Bình phương của bốn số trên ba bộ gá. Chúng đổi phần cho nhau, còn tổng lần nào cũng là 12.](figs/06-vi.svg)

Khi ô góc dưới bằng $0$, trên đường chéo là các trị riêng, và bình phương của chúng chiếm $4+4=8$ trong số $12$. Phần $4$ còn lại phải ở đâu đó, mà chỉ còn mỗi ô góc trên. Thành ra chưa ai chạm vào thanh thì số $2$ ấy đã phải lớn đúng chừng đó rồi. Nếu chẳng còn phần nào cho ô góc trên thì cỗ máy tách rời được hoàn toàn theo những phương vuông góc.

## Con đường đã đi

![Hình 7. Từ một đường thẳng máy giữ nguyên đến tấm biển hoàn chỉnh.](figs/07-vi.svg)

Bác thợ tiện kẹp xong phôi, đội mũ lên và phủi vụn bánh mì khỏi cây ê ke. Rồi bác hất đầu về phía giá. Trong đám phôi trên ấy, bác bảo, có những cái mà cả ô góc trên cũng bằng $0$. Những cái ấy tách rời ra được hoàn toàn, mà chỉ cần toàn góc vuông. Bác chưa bao giờ đánh dấu chúng, vì làm thế thì khôn ngoan quá.

Có phải kẹp thử từng phôi trên giá thì mới biết là những cái nào không? Hay chỉ cần đứng ngoài gõ một cái là nghe ra?

## Bí mật toán học

> **Dạng Schur:** ma trận vuông $A$ được viết ở dạng Schur khi $A=QTQ^{*}$, trong đó $Q$ là ma trận unita, tức là $Q^{*}Q=I$, và $T$ là ma trận tam giác trên.
>
> **Định lý Schur:** mọi toán tử trên một không gian tích vô hướng phức hữu hạn chiều đều có một cơ sở trực chuẩn mà theo đó ma trận của nó là tam giác trên. Vậy ma trận vuông phức nào cũng có dạng Schur.
>
> **Đường chéo chính của $T$** gồm các trị riêng, mỗi trị riêng xuất hiện đúng bằng số lần nó là nghiệm của đa thức đặc trưng. Thứ tự của chúng do ta chọn.
>
> **Tổng bình phương:** $\displaystyle\sum_{j,k}|a_{jk}|^2=\sum_{j}|\lambda_j|^2+\sum_{j<k}|t_{jk}|^2$.
>
> **Trên trường số thực**, định lý đúng với những ma trận có mọi trị riêng đều thực, và khi ấy $Q$ cũng thực.

Cách đọc các ký hiệu: các cột của $Q$ là các thanh, còn $Q^{*}$ là $Q$ đổi hàng thành cột và thay mỗi số bằng số phức liên hợp của nó. Ma trận thỏa mãn $Q^{*}Q=I$ gọi là ma trận unita, nếu gồm toàn số thực thì gọi là ma trận trực giao. Nó giữ nguyên mọi độ dài. Số $a_{jk}$ đứng ở hàng $j$, cột $k$ của $A$, và $j<k$ là các ô phía trên đường chéo chính. Hai gạch $|\ |$ chỉ độ lớn của một số phức. Dạng Schur không duy nhất: lấy các thanh theo thứ tự khác thì các số phía trên đường chéo cũng khác, nhưng tổng bình phương của chúng thì không đổi.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường máy giữ nguyên | Mũi tên duy nhất không lệch sang phải | Đặt thanh thứ nhất vào chỗ có ích |
| Bộ gá trực chuẩn | Cây ê ke trên cái đinh của nó | Không mảnh nào dài hơn cú đẩy |
| Ma trận tam giác trên | Thanh thứ hai dựa vào thanh thứ nhất | Tính từ dưới lên |
| Định lý Schur | Đặt một thanh, bớt một mặt số | Có bộ gá cho mọi cỗ máy phức |
| Tổng bình phương | Mười hai vẫn là mười hai | Biết xoay thanh cách nào cũng không xóa được phần nào |

## Thử nghĩ xem

1. Tấm biển $\begin{pmatrix}0&0\\1&0\end{pmatrix}$ không phải tam giác trên. Phải lấy những thanh nào, theo thứ tự nào, để nó thành tam giác trên?
2. Vì sao với một cỗ máy thực có ba mặt số, bác thợ tiện lúc nào cũng bắt đầu được mà không cần đến số phức? Và vì sao điều đó chưa chắc giúp được bác khi đặt thanh thứ hai?
3. Một cỗ máy có tấm biển $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ và các trị riêng $3$ và $1$. Tổng bình phương cho biết gì về ô góc trên trong dạng Schur của nó?

::: {.answers}
**Lời giải.** 1. Vẫn hai thanh cũ, nhưng theo thứ tự $(0,1)$ rồi $(1,0)$. Máy đưa $(0,1)$ về vector 0 và đưa $(1,0)$ đến $(0,1)$, nên tấm biển thành $\begin{pmatrix}0&1\\0&0\end{pmatrix}$. 2. Khi ấy đa thức đặc trưng có bậc $3$. Đồ thị của nó đi từ bên này sang bên kia trục hoành, nên nó có một nghiệm thực, và nghiệm ấy cho một đường thẳng thực mà máy giữ nguyên. Phần còn lại là một cỗ máy hai mặt số, mà cỗ máy ấy có thể là phép quay góc vuông. 3. Tổng bình phương của bốn số là $4+1+1+4=10$, còn các trị riêng đã chiếm $9+1=10$. Không còn phần nào cho ô góc trên, nên ô ấy bằng $0$.
:::

## Ghi chú lịch sử

**Người đứng tít cuối giảng đường.** Định lý mang tên Issai Schur, người đã dạy nhiều năm ở Berlin. Ông soạn bài rất kỹ, và giờ giảng của ông rất đông người nghe. Walter Ledermann kể lại một lớp đại số có chừng $400$ sinh viên. Hôm nào chỉ kiếm được chỗ ở cuối phòng, Ledermann phải dùng đến ống nhòm xem hát mới nhìn thấy thầy đôi chút. Năm 1935, chính quyền Quốc xã tước chức giáo sư của Schur vì ông là người Do Thái, và năm 1939 ông rời nước Đức sang Palestine. Định lý mang tên ông cho biết: ma trận vuông phức nào cũng có một bộ gá trực chuẩn làm cho mọi số bên dưới đường chéo chính bằng $0$.

*Nguồn: MacTutor History of Mathematics Archive, Đại học St Andrews, bài "Issai Schur".*
