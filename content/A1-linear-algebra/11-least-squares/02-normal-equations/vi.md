---
title: Cách cân một con mèo không muốn bị cân
form: 2
quote: "Xin ghi rõ: mèo nặng bao nhiêu khi không có giỏ, giỏ nặng bao nhiêu khi không có mèo, và vì sao người cân bị cào."
by: "Tờ khai của ông làm giỏ cáp, trang một"
---

Trên ngọn đồi phía bắc có một chiếc giỏ chạy bằng dây cáp, chuyên chở thư từ, xúp nóng và thú nhỏ lên đài thiên văn. Người làm ra nó là một ông rất nghiêm. Khách nào muốn đi, ông đòi một lá thư ghi hai con số: khách nặng bao nhiêu, và chiếc giỏ khách ngồi nặng bao nhiêu. Vì thế sáng thứ ba, bác Henry gạt mấy tấm bản đồ sao sang một bên, đặt cái cân nhà bếp lên bàn, rồi kính cẩn mời mèo Euclid.

Phải cân ba lần. Lần đầu, mèo đứng một mình trên cân, nhưng cái đuôi thì vẫn gác trên mặt bàn, phòng khi cần đến. Lần thứ hai cân chiếc giỏ không. Lần thứ ba thì mèo đã nằm vào giỏ và nhất định không ra nữa, đành cân cả hai, có Oliver giữ thành giỏ cho yên.

| Trên bàn cân | Kim chỉ |
|---|---:|
| Mèo | 3 kg |
| Giỏ | 4 kg |
| Mèo nằm trong giỏ | 10 kg |

![Hình 1. Ba lần cân. Ba cộng bốn không ra mười.](figs/01-vi.svg)

::: {.verse}
**Cân mèo**

| Mèo bước lên bàn cân,
| Gác đuôi xuống bàn ngoài.
| Kim đọc to: "Ba ký!"
| Đuôi ấy là đuôi ai?
|
| Cân cả mèo lẫn giỏ,
| Cậu bé tì tay vào.
| Kim nhảy lên mười ký,
| Tay nặng đến nhường nào?
|
| Cân không hề nói dối,
| Đặt gì nó báo ngay.
| Chỉ quên không ghi chú:
| "Có thêm một bàn tay."
:::

Oliver muốn viết luôn "mèo 3, giỏ 4" và quên hẳn lần cân thứ ba, vì lần ấy cậu bị cào. Bác Henry lắc đầu. Lần đầu cân thiếu một cái đuôi, lần cuối cân thừa một bàn tay, còn cây kim của cái cân ấy xưa nay chưa đứng yên hẳn cho ai bao giờ. "Lần nào cũng sai một chút," bác bảo, "mà sai bao nhiêu thì bác cháu mình chịu. Vậy cháu định quên lần nào?" Đúng ra thì nên cân lại con mèo. Nhưng mèo đã leo lên nóc tủ, và trông vẻ mặt thì chắc đến thứ tư mới chịu xuống.

## Hai ẩn, ba lần cân

Gọi $c$ là cân nặng của mèo và $k$ là cân nặng của giỏ. Ba lần cân là ba phương trình:

$$c=3,\qquad k=4,\qquad c+k=10$$

Không cặp số nào thỏa mãn cả ba. Gặp trường hợp này, ta tìm **nghiệm bình phương tối thiểu**: lấy các độ lệch bình phương lên rồi cộng lại, cặp số nào cho tổng nhỏ nhất thì chọn. Cứ thử hết cặp này đến cặp khác thì chắc ấm nước sôi cạn vẫn chưa xong. Truyện này có một cách nhanh hơn, tên là **phương trình chuẩn**. Chữ "chuẩn" dịch từ chữ "normal". Trong hình học, đó là một từ cổ có nghĩa là "vuông góc", chính là chữ "pháp" trong "pháp tuyến", và lát nữa ta sẽ cần đến một góc vuông.

Trước hết, viết ba lần cân thành $A\mathbf x\approx\mathbf b$. Mỗi ẩn một cột, mỗi lần cân một hàng. Số $1$ nghĩa là "có trên cân", số $0$ nghĩa là "không có".

$$A=\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix},\qquad \mathbf x=\begin{pmatrix}c\\k\end{pmatrix},\qquad \mathbf b=\begin{pmatrix}3\\4\\10\end{pmatrix}$$

Một chiếc cân hoàn hảo có thể chỉ những số nào? Mèo và giỏ nặng bao nhiêu cũng được, nhưng số thứ ba luôn bằng tổng hai số đầu. Mọi điểm $(c;k;c+k)$ hợp lại thành một mặt phẳng trong không gian, như một mặt bàn đặt nghiêng, rộng mãi không có mép. Đó là không gian cột của $A$, vì điểm nào ở đó cũng là $c$ lần cột thứ nhất cộng $k$ lần cột thứ hai. Còn điểm $\mathbf b$, gồm ba số chỉ của cân, thì không nằm trên mặt bàn ấy. Nó treo ở phía trên, vì $10$ lớn hơn $3+4$.

![Hình 2. Mọi điều mà hai cân nặng có thể nói là một mặt phẳng. Ba số chỉ của cân là điểm b ở phía trên. Điểm gần nhất trên mặt phẳng là p, ghép từ hai cột.](figs/02-vi.svg)

## Sợi dây trên mặt bàn

Vậy cả câu chuyện gom lại thành một câu hỏi: một ngọn đèn treo phía trên mặt bàn, chỗ nào của bàn gần đèn nhất?

Giáo sư Abel buộc một sợi dây vào đèn, kéo dây xuống bàn, khi chỗ này, khi chỗ khác, mỗi lần lại bấm móng tay vào nơi dây chạm gỗ. Sợi dây ngắn nhất là sợi đứng thẳng góc với mặt bàn.

![Hình 3. Dây tới p vuông góc với mặt bàn. Dây tới một điểm q khác là cạnh huyền của một tam giác vuông.](figs/03-vi.svg)

Chẳng có gì tình cờ ở đây. Gọi $\mathbf p$ là chân của sợi dây đứng thẳng, $\mathbf q$ là một điểm khác bất kỳ trên bàn. Ngọn đèn, $\mathbf p$ và $\mathbf q$ làm thành một tam giác vuông tại $\mathbf p$. Dây tới $\mathbf q$ là cạnh huyền, mà cạnh huyền thì luôn dài hơn từng cạnh góc vuông. Vậy mọi điểm khác trên bàn đều xa đèn hơn $\mathbf p$.

Sợi dây đứng thẳng chính là phần dư $\mathbf r=\mathbf b-\mathbf p$, tức số chỉ của cân trừ đi số mà ta đoán. Vậy khỏi phải dò tìm một tổng nhỏ nhất. Chỉ cần tìm một góc vuông, mà góc vuông thì thử được.

## Thử hai cạnh là đủ

Trên mặt bàn có vô số hướng. Chẳng lẽ phải thử sợi dây với từng hướng một? Cứ hỏi ông thợ mộc. Muốn biết chân bàn có vuông với mặt bàn không, ông áp ê ke vào một cạnh, rồi áp vào cạnh kia, xong thì đi ăn trưa.

Ông làm đúng. Hai mũi tên vuông góc khi tích vô hướng của chúng bằng $0$. (Nhân từng cặp số rồi cộng lại, như ở chương 1.) Nếu $\mathbf r$ có tích vô hướng bằng $0$ với cột thứ nhất và với cột thứ hai, thì với $c$ lần cột này cộng $k$ lần cột kia cũng bằng $0$, mà mọi mũi tên nằm trên mặt bàn đều có dạng như thế. Vậy mỗi cột thử một lần là đủ. Phần dư là $\mathbf r=(3-c;\ 4-k;\ 10-c-k)$, nên hai phép thử là:

$$\begin{aligned}(1;0;1)\cdot\mathbf r&=(3-c)+(10-c-k)=0\\(0;1;1)\cdot\mathbf r&=(4-k)+(10-c-k)=0\end{aligned}$$

Chuyển các ẩn sang một vế:

$$\begin{aligned}2c+k&=13\\c+2k&=14\end{aligned}$$

Hai phương trình, hai ẩn, và lần này chúng không cãi nhau. Hai lần phương trình đầu trừ phương trình sau được $3c=12$, vậy $c=4$, rồi $k=13-8=5$. Nghiệm bình phương tối thiểu là mèo $4$ ki-lô-gam, giỏ $5$ ki-lô-gam. Chưa lần cân nào bảo mèo nặng $4$ hay giỏ nặng $5$ cả.

| Oliver tin lần cân nào | Mèo | Giỏ | Phần dư | Tổng bình phương |
|---|---:|---:|---:|---:|
| Thứ nhất và thứ hai | 3 | 4 | 0; 0; 3 | 9 |
| Thứ nhất và thứ ba | 3 | 7 | 0; −3; 0 | 9 |
| Thứ hai và thứ ba | 6 | 4 | −3; 0; 0 | 9 |
| Không tin hẳn lần nào | 4 | 5 | −1; −1; 1 | 3 |

Nghiệm này đem phần lệch chia đều. Lần cân nào cũng nhường một ki-lô-gam, không lần nào phải gánh cả ba.

## Viết gọn trong một dòng

Ma trận làm được cả hai phép thử cùng lúc. Đặt các cột của $A$ nằm xuống thành hàng, ta được ma trận chuyển vị $A^{\mathsf T}$, đã gặp ở chương 3. Mỗi hàng của $A^{\mathsf T}$ bây giờ gặp phần dư một lần, và câu "phép thử nào cũng ra $0$" được viết là $A^{\mathsf T}(\mathbf b-A\hat{\mathbf x})=\mathbf 0$. Nhân bung dấu ngoặc ra, rồi chuyển phần có $\hat{\mathbf x}$ sang vế kia:

$$A^{\mathsf T}A\,\hat{\mathbf x}=A^{\mathsf T}\mathbf b$$

Đó là **phương trình chuẩn** (đúng ra là một hệ, mỗi ẩn một phương trình). Chiếc mũ trên $\hat{\mathbf x}$ nhắc rằng đây là nghiệm bình phương tối thiểu, chưa chắc thỏa mãn được mọi phương trình ban đầu.

![Hình 4. Ba lần cân thu lại thành hai phương trình. Ma trận nhỏ đếm xem mỗi thứ lên cân mấy lần, và hai thứ lên cân cùng nhau mấy lần.](figs/04-vi.svg)

Ở đây ma trận nhỏ có nghĩa rất đời thường. Mèo lên cân $2$ lần, trong đó $1$ lần cùng với giỏ, và những lần có mèo cộng lại được $13$. Có cân con mèo ấy với chiếc giỏ ấy một nghìn lần thì cũng chỉ ra hai phương trình. Số phương trình chuẩn bằng số ẩn, không phụ thuộc số lần đo.

Một ẩn thì một phép thử. Khi ba chiếc thước bảo thanh đồng dài $10$, $12$ và $11$ xen-ti-mét, phương trình chuẩn là $3\hat x=33$, vậy $\hat x=11$, đúng bằng trung bình. Vậy con số trung bình ở truyện trước cũng chui ra từ một phương trình chuẩn.

## Con mèo không chịu ra khỏi giỏ

Phương trình chuẩn có phải lúc nào cũng cho đúng một nghiệm? Giả sử mèo không chịu dậy, và cả ba lần đều phải cân mèo lẫn giỏ, được $9$, $10$ và $8$. Hai cột của $A$ khi ấy đều là $(1;1;1)$, nên hai phép thử thật ra chỉ là một:

$$3c+3k=27$$

Ta biết tổng là $9$, ngoài ra không biết gì. Có thể mèo nặng $4$ trong chiếc giỏ nặng $5$, cũng có thể mèo nặng $8$ trong chiếc giỏ nặng $1$. Mọi điều chiếc cân có thể nói bây giờ chỉ còn là một đường thẳng, không còn là cả mặt bàn, vì cột thứ hai không mở thêm hướng nào mới.

![Hình 5. Khi hai cột giống nhau, mỗi điểm của đường thẳng c + k = 9 là một nghiệm bình phương tối thiểu. Giá trị khớp của chúng như nhau.](figs/05-vi.svg)

Vậy phải có một điều kiện. Nếu các cột của $A$ **độc lập tuyến tính**, nghĩa là không cột nào ghép được từ những cột còn lại, thì có đúng một nghiệm bình phương tối thiểu. Lý do như sau. Một hệ vuông chỉ có thể mất tính duy nhất ấy khi ma trận của hệ đưa một $\mathbf x\ne\mathbf 0$ nào đó về vector $\mathbf 0$. Giả sử $A^{\mathsf T}A$ làm như thế. Hãy lấy tích vô hướng của $\mathbf x$ với $A^{\mathsf T}A\mathbf x$. Với ba lần cân đầu tiên, tích ấy là $c(2c+k)+k(c+2k)$, cũng chính là $c^2+k^2+(c+k)^2$: lấy ba số mà chiếc cân hoàn hảo sẽ chỉ, bình phương lên rồi cộng lại. Ma trận nào cũng vậy, vì các số của $\mathbf x$ pha các phép thử theo đúng cách đã pha các cột: $\mathbf x\cdot A^{\mathsf T}A\mathbf x=A\mathbf x\cdot A\mathbf x$. Vì $A^{\mathsf T}A\mathbf x=\mathbf 0$, tổng các bình phương này bằng $0$. Khi đó bình phương nào cũng bằng $0$, nên $A\mathbf x=\mathbf 0$, tức là có một cột ghép được từ các cột kia. Các cột đã độc lập thì không thể có chuyện đó. Còn khi các cột phụ thuộc nhau, nghiệm có nhiều, nhưng giá trị khớp $A\hat{\mathbf x}$ vẫn chỉ có một, vì mặt bàn vẫn chỉ có một điểm gần nhất.

## Chiếc máy làm ra bóng

Tuần ấy còn mười một vị khách nữa muốn đi giỏ, vị nào cũng được cân ba lần đúng theo cách trên. Khi đó chỉ có các số chỉ của cân là đổi, còn $A$ giữ nguyên. Alice chẳng muốn giải mười hai hệ. Các cột đã độc lập tuyến tính thì ma trận nhỏ có nghịch đảo (chương 3), tức là ma trận làm ngược lại việc của nó, nên cô giải một lần dùng mãi: $\hat{\mathbf x}=(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf b$. Nhân thêm $A$ vào phía trước, ta có một ma trận đưa thẳng các số chỉ tới giá trị khớp $A\hat{\mathbf x}$:

$$P=A(A^{\mathsf T}A)^{-1}A^{\mathsf T}=\frac13\begin{pmatrix}2&-1&1\\-1&2&1\\1&1&2\end{pmatrix}$$

Có thể tìm các số ấy từng cột một. Với bộ số $(1;0;0)$, hai phép thử cho $2c+k=1$ và $c+2k=0$, nên $c=\frac23$ và $k=-\frac13$. Giá trị khớp $(c;k;c+k)$ là $\frac13(2;-1;1)$, đúng cột thứ nhất của $P$. Tên nó là **ma trận chiếu**, vì điểm nào cũng được thả thẳng góc xuống mặt bàn, như cái bóng khi mặt trời đứng đúng đỉnh đầu. Bộ số $(3;4;10)$ rơi xuống $(4;5;9)$. Điểm nào đã nằm sẵn trên bàn thì nằm yên, nên chiếu hai lần cũng như chiếu một lần.

![Hình 6. Ma trận chiếu đưa các số chỉ tới giá trị khớp. Dùng thêm lần nữa thì không có gì thay đổi.](figs/06-vi.svg)

Oliver chê công thức dài. Cậu mở ngoặc, viết $A^{-1}(A^{\mathsf T})^{-1}$, gạch hết những thứ giống nhau, rồi kết luận $P$ chẳng làm gì cả. Nói vậy thì số đo nào cũng hoàn hảo sẵn, kể cả khi cái đuôi còn gác trên mặt bàn. Cậu sai ngay từ bước đầu. $A$ có ba hàng, hai cột, mà chỉ ma trận vuông mới có thể có nghịch đảo. Riêng $A$ thì không đảo được, chỉ $A^{\mathsf T}A$ mới đảo được.

Chuyện một số đo gộp nhiều ẩn vẫn gặp luôn. Khi bệnh viện chụp cắt lớp, mỗi tia X đi xuyên qua người rồi mang về một con số chung cho mọi thứ nó gặp trên đường, y như chiếc cân báo chung cả mèo lẫn giỏ. Có nhiều phương pháp để tách từng phần ra khỏi những con số chung ấy, và bình phương tối thiểu là một trong số đó.

## Con đường đã đi

![Hình 7. Từ số chỉ của cân đến nghiệm bình phương tối thiểu, đi qua một góc vuông.](figs/07-vi.svg)

Bác Henry viết thư cho người làm giỏ: mèo 4, giỏ 5.

::: {.verse}
**Sợi dây và mặt bàn**

| Đèn treo lơ lửng trên cao,
| Dây nào ngắn nhất? Dây nào đứng ngay.
| Ê ke áp cạnh bên này,
| Áp thêm cạnh nọ, buông tay được rồi.
| Cột nào cũng một câu thôi,
| Nghìn trang số chép, mấy lời là xong.
| Chỉ khi hai cột song song,
| Chỉ hay tổng số, riêng không biết gì.
:::

Mèo chẳng đợi thư trả lời. Nó tự đi bộ về bằng bốn chân của mình, ngang qua cái cây nhỏ bác Henry trồng dưới cửa sổ đài thiên văn. Tuần nào bác cũng đo cây. Các con số cứ lớn dần, nhưng lớn không đều. Nếu thứ phải tìm không phải là một cân nặng mà là cả một đường thẳng thì làm thế nào? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> Cho ma trận $A$ có $m$ hàng, $n$ cột, và vector $\mathbf b$ gồm $m$ số.
>
> **Định lý (phương trình chuẩn).** $\hat{\mathbf x}$ làm cho $\lVert\mathbf b-A\mathbf x\rVert$ nhỏ nhất khi và chỉ khi $A^{\mathsf T}A\,\hat{\mathbf x}=A^{\mathsf T}\mathbf b$. Điều này có nghĩa là $\mathbf r=\mathbf b-A\hat{\mathbf x}$ vuông góc với mọi cột của $A$.
>
> **Khi nào chỉ có một nghiệm.** $A^{\mathsf T}A$ khả nghịch khi và chỉ khi các cột của $A$ độc lập tuyến tính. Khi ấy $\hat{\mathbf x}=(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf b$ là nghiệm bình phương tối thiểu duy nhất.
>
> **Khi nào có nhiều nghiệm.** Nếu các cột phụ thuộc tuyến tính thì mọi nghiệm bình phương tối thiểu có dạng $\hat{\mathbf x}+\mathbf z$ với $A\mathbf z=\mathbf 0$. Chúng có chung một giá trị khớp.
>
> **Phép chiếu.** Nếu các cột độc lập tuyến tính thì $P=A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ đưa $\mathbf b$ tới giá trị khớp $\mathbf p=A\hat{\mathbf x}$. Ta có $P^2=P$ và $P^{\mathsf T}=P$.

Ký hiệu $\lVert\mathbf v\rVert$ là độ dài của $\mathbf v$, $A^{\mathsf T}$ là ma trận $A$ có các cột đặt nằm xuống thành hàng, còn $M^{-1}$ là ma trận làm ngược lại việc của $M$. Phần chứng minh đã nằm trong truyện: góc vuông cho đường ngắn nhất, và mỗi cột thử một lần thì biết chắc có góc vuông.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian cột của hai ẩn | Mặt bàn đặt nghiêng | Thấy mọi điều hai cân nặng có thể nói |
| Góc vuông | Sợi dây đứng thẳng | Biết điểm gần nhất mà không phải dò |
| Mỗi cột một phép thử | Ông thợ mộc áp ê ke vào hai cạnh | Có số phương trình bằng số ẩn |
| Phương trình chuẩn | Đếm xem ai lên cân cùng ai | Tính ra nghiệm bình phương tối thiểu |
| Các cột độc lập tuyến tính | Mèo ra khỏi giỏ để cân riêng | Chắc chắn chỉ có một nghiệm |
| Ma trận chiếu | Cái bóng ngay phía dưới | Đưa thẳng số đo tới giá trị khớp |

## Thử nghĩ xem

1. Mèo được cân riêng thêm một lần, và lần này cái đuôi cũng ở trên cân. Những số nào trong $A^{\mathsf T}A$ thay đổi?
2. Kim chỉ $3$, $4$ và $7$. Bây giờ $\mathbf b$ nằm ở đâu, và phần dư là gì?
3. Oliver bảo nghiệm bình phương tối thiểu phải có ít nhất một phần dư bằng $0$, vì thế nào cũng có một lần cân đúng. Bạn sẽ cho cậu xem gì?

::: {.answers}
**Lời giải.** 1. Chỉ số đếm mèo với chính nó đổi từ $2$ thành $3$. Giỏ không lên cân nên các số khác giữ nguyên. 2. Điểm ấy đã nằm sẵn trên mặt bàn, vì $3+4=7$. Phần dư là $(0;0;0)$, và nghiệm bình phương tối thiểu chính là nghiệm bình thường: mèo $3$, giỏ $4$. 3. Cho cậu xem phần dư trong truyện này, $(-1;-1;1)$. Nghiệm ấy không chọn ra một lần cân thắng cuộc, mà để mỗi lần nhường một ít.
:::

## Ghi chú lịch sử

**Vì sao gọi là "chuẩn"?** Gauss dùng tên này vào năm 1822, với chữ "normal", mà trong hình học có nghĩa là "vuông góc". Chữ ấy ở lại trong sách vở đã hai trăm năm, và hợp với sợi dây treo trên mặt bàn của chúng ta. Nhưng ta không biết lúc đặt tên Gauss có nghĩ đến sợi dây nào không. Hai nhà nghiên cứu lịch sử thống kê, William Kruskal và Stephen Stigler, đã xem xét nhiều cách giải thích mà không thấy cách nào thỏa đáng. Vậy góc vuông giúp ta nhớ cái tên, còn cái tên có đúng từ đó mà ra không thì chưa ai dám chắc.

*Nguồn: Jeff Miller, trang về những lần dùng sớm nhất của các từ toán học, vần N, trên MacTutor, dẫn nghiên cứu của Kruskal và Stigler về từ "normal".*
