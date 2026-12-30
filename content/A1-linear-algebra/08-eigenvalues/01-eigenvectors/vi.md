---
title: Mũi tên không chịu đổi phương
form: 2
quote: "Theo bản đồ thì đây là tiệm bánh. Lũ vịt thì không nghĩ thế."
by: "Oliver, giữa ao"
---

Hội đồng thị trấn đặt in một tấm bản đồ không bao giờ rách, nên ông thợ in đem in lên cao su. In xong, ông treo góc trên bên phải vào một cái đinh cho khô, rồi đi vắng cả mùa đông và quên khuấy. Suốt mùa đông tấm bản đồ treo lủng lẳng, chẳng nghĩ ngợi gì, cứ nặng trĩu mà tự kéo mình dài mãi theo đường chéo. Mùa xuân, người ta trải tấm cao su lên bàn trong xưởng của giáo sư Abel, căn nhà gạch đỏ ở cuối ngõ. Đường chéo từ góc nọ đến góc kia đã dài gấp ba, còn cao su thì già quá rồi, không co lại được nữa.

Oliver không biết chuyện ấy. Cậu chỉ muốn mua bánh. Dưới bản đồ có in dòng chữ "1 cm là một ô phố", nên cậu đặt thước lên tấm cao su mà đo. Từ tòa thị chính đến tiệm bánh là 2 cm về phía đông và 1 cm về phía bắc. Cậu đi hai ô phố về phía đông, một ô phố về phía bắc, rồi ngẩng đầu lên. Cậu đang đứng giữa ao vịt.

Ăn mặc thế này thì chẳng dám gặp ai, nên cậu quyết định đi tàu về nhà. Cứ theo thước mà tính thì nhà ga ở ba ô phố về phía đông, ba ô phố về phía bắc. Cậu cứ hướng đông bắc mà đi, và mới được một phần ba đường đã thấy nhà ga trước mặt.

Lạ thật. Về tiệm bánh và bưu điện, tấm bản đồ đều sai, còn về cái ao thì sai bét. Về nhà ga thì cũng sai, nhưng chỉ sai quãng đường, còn hướng đi thì đúng hoàn toàn. Một tấm bản đồ đã méo mó cả, sao vẫn chỉ đúng được một con đường? Và liệu còn con đường nào như thế nữa không?

## Mùa đông đã làm gì các mũi tên

Cô bé Alice đặt bản đồ thật cạnh bản đồ cao su. Trên mỗi tấm, cô vẽ những mũi tên đi từ tòa thị chính đến từng nơi rồi đo bằng cùng một cây thước. Mỗi mũi tên được ghi bằng hai số: số xentimét về phía đông rồi số xentimét về phía bắc. Đi về phía nam thì tính là số âm.

![Hình 1. Bản đồ thật và bản đồ cao su, vẽ cùng tỷ lệ. Các ô chấm trên cả hai bản đồ đều rộng 1 cm, vì cây thước của Oliver không giãn ra. Thị trấn hình vuông đã thành một hình thoi dài.](figs/01-vi.svg)

| Nơi đến | Mũi tên thật | Mũi tên trên cao su | Chuyện gì đã xảy ra |
|---|---:|---:|---|
| Tiệm bánh | (1; 0) | (2; 1) | Lệch hướng |
| Bưu điện | (0; 1) | (1; 2) | Lệch hướng |
| Ao vịt | (2; 1) | (5; 4) | Lệch hướng |
| Nhà ga | (1; 1) | (3; 3) | Dài gấp 3, hướng như cũ |
| Cầu cũ | (1; −1) | (1; −1) | Không có gì |

Thì ra vì thế mà Oliver lội xuống ao. Tiệm bánh trên cao su nằm ở $(2;1)$, mà ngoài thị trấn thật, chỗ ấy là cái ao.

Cao su giãn đều, nên chỉ cần biết hai hàng đầu của bảng là suy ra mọi hàng khác. Nơi nào cách tòa thị chính $x$ cm về phía đông và $y$ cm về phía bắc thì sẽ dời đến $x$ lần $(2;1)$ cộng $y$ lần $(1;2)$. Viết thành **ma trận**, tức là một bảng số có hai cột cho biết $(1;0)$ và $(0;1)$ dời đến đâu (xem mục 3.1), ta được:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix},\qquad A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}2x+y\\x+2y\end{pmatrix}$$

Alice gọi mùa đông ấy là một cỗ máy: bỏ mũi tên thật $\mathbf v$ vào, mũi tên cao su $A\mathbf v$ chạy ra.

::: {.verse}
**Cậu bé tin tấm cao su**

| Cậu mở bản đồ đi,
| Định mua vài ổ bánh.
| Dưới chân là cái gì?
| Ùm một cái, ao lạnh!
|
| Cậu hỏi ông vịt già:
| "Tiệm bánh đâu, chỉ với?"
| Vịt đáp: "Đây nhà ta.
| Bánh nào mà cậu đợi?"
|
| "Bản đồ sai hết rồi,
| Chẳng đường nào đi được!"
| "Còn một đường đúng thôi:
| Đường ra ga. Mời bước!"
:::

## Mũi tên không rời đường thẳng của mình

Sức kéo đi từ góc nọ đến góc kia, và vì vậy phần lớn các con đường bị lệch. Hãy xem đường ra ao vịt. Mũi tên ấy vừa đi dọc theo sức kéo, vừa chệch ngang. Phần dọc dài ra gấp ba. Phần ngang giữ nguyên, vì tấm cao su này dài ra mà không hẹp lại. Một phần dài ra, phần kia thì không, thế là mũi tên ngả về phía phần dài ra.

Đường đến nhà ga không có phần ngang. Nó chạy đúng theo sức kéo nên không có gì làm nó ngả đi. Đường ra cầu cũ thì không có phần dọc, nên nằm yên như chưa hề có mùa đông nào.

![Hình 2. Mũi tên thật vẽ nét đứt, mũi tên trên cao su màu cam. Ba mũi tên ngả về phía sức kéo. Hai mũi tên không rời đường thẳng của mình.](figs/02-vi.svg)

Một mũi tên như hai mũi tên sau cùng được gọi là **vector riêng** của cỗ máy. Đi qua máy, vector riêng vẫn nằm trên đường thẳng cũ, chỉ có độ dài được nhân với một số. Ta nói đường thẳng ấy là **đường được giữ nguyên**. Số ấy gọi là **trị riêng** (nhiều sách viết là giá trị riêng), ký hiệu $\lambda$, đọc là lam-đa:

$$A\mathbf v=\lambda\mathbf v$$

Bên trái là cả một cỗ máy với bốn con số cùng làm việc. Bên phải chỉ là một phép nhân. Với riêng mũi tên này, hai bên cho cùng một kết quả. Mũi tên đến nhà ga có $\lambda=3$, mũi tên ra cầu cũ có $\lambda=1$. Chữ "riêng" dịch từ chữ "eigen" của tiếng Đức: đây là những mũi tên của riêng cỗ máy ấy.

Muốn thử một mũi tên, không cần đo góc. Cho nó qua máy một lần, rồi xem hai số của nó có được nhân với cùng một số hay không. Mũi tên ra ao là $(2;1)$, qua máy thành $(5;4)$. Số thứ nhất gấp $2{,}5$ lần, số thứ hai gấp $4$ lần. Vậy mũi tên ra ao không phải là vector riêng. Nếu có một số bằng $0$ thì số ấy phải vẫn là $0$, vì nhân $0$ với số nào cũng được $0$, và khi đó số còn lại cho biết đã gấp mấy lần. Tiệm bánh không qua được phép thử này: $(1;0)$ thành $(2;1)$, số $0$ đã hóa ra $1$.

Oliver đi hết một vòng tròn để tìm thêm. Cậu lần lượt bỏ vào máy những mũi tên dài bằng nhau, mỗi mũi tên một hướng.

![Hình 3. Mười hai mũi tên dài bằng nhau, trước và sau khi qua máy. Đường tròn thành một elip dài, và chỉ những mũi tên nằm trên hai đường nét đứt là không lệch hướng. Đó là hai đường được giữ nguyên.](figs/03-vi.svg)

Ở mọi hướng khác, mũi tên đều lệch đi một chút, vì nó có cả phần dọc lẫn phần ngang. Vậy cỗ máy này có đúng hai đường được giữ nguyên.

## Con số cho biết điều gì

Số $\lambda$ cho biết cuộc sống trên con đường ấy thay đổi ra sao. Nếu $\lambda$ lớn hơn $1$, mọi nhà trên đường dời ra xa hơn. Nếu $\lambda=1$, chẳng ai nhận thấy gì. Nếu $\lambda$ nằm giữa $0$ và $1$, con đường ngắn lại. Hai trường hợp còn lại thì bất nhã hơn. Khi $\lambda=0$, cả con đường bị ép bẹp vào tòa thị chính. Khi $\lambda$ âm, nhà nào cũng nhảy sang phía bên kia tòa thị chính. Mũi tên khi ấy chỉ ngược lại, nhưng vẫn nằm trên đường thẳng của mình, nên vẫn được tính là vector riêng.

![Hình 4. Một mũi tên và sáu trị riêng. Mũi tên xanh đi vào, mũi tên cam đi ra trên cùng một đường thẳng.](figs/04-vi.svg)

Oliver có nhiều vector riêng hơn là cậu tưởng. Nhà ga ở $(1;1)$, nhưng trên cùng con đường còn có tiệm mũ ở $(2;2)$, và tiệm mũ dời đến $(6;6)$, cũng xa gấp ba. Loại máy này đối xử với mũi tên dài và mũi tên ngắn như nhau: trước khi vào máy, $\mathbf v$ được kéo giãn $c$ lần thì kết quả cũng dài ra $c$ lần. Lý do nằm ngay trong công thức: khi cả $x$ và $y$ lớn gấp $c$ lần thì $2x+y$ và $x+2y$ cũng lớn gấp $c$ lần.

$$A(c\mathbf v)=c\,A\mathbf v=c\lambda\mathbf v=\lambda(c\mathbf v)$$

Vậy nhân một vector riêng với số nào khác $0$, ta lại được một vector riêng có cùng $\lambda$. Tìm được một mũi tên như thế là có luôn cả con đường.

![Hình 5. Con đường đến nhà ga. Mọi nhà trên đường đều có trị riêng 3, kể cả những nhà ở phía bên kia tòa thị chính.](figs/05-vi.svg)

Có một mũi tên phải mời ra ngoài, đó là mũi tên dài bằng $0$. Một người chẳng bao giờ rời tòa thị chính thì thấy bản đồ nào cũng đúng, và cũng vì thế mà không kể được gì về bản đồ. Với vector $\mathbf 0$, $A\mathbf 0=\lambda\mathbf 0$ đúng cho mọi $\lambda$, nên nếu nhận cả vector ấy thì số nào cũng thành trị riêng. Vì vậy vector riêng phải khác vector $\mathbf 0$. Còn *con số* $\lambda$ thì được phép bằng $0$, như ở con đường bị ép bẹp vừa rồi.

## Máy nào cũng có con đường như thế chăng?

Đến lúc này Oliver tin chắc rằng máy nào cũng giấu hai con đường như thế. Giáo sư liền đặt thêm bốn cỗ máy lên bàn.

![Hình 6. Bốn cỗ máy. Đường nét đứt là đường được giữ nguyên. Phép quay một phần tư vòng không giữ đường nào.](figs/06-vi.svg)

| Cỗ máy | Đường được giữ nguyên | Trị riêng |
|---|---|---|
| Tấm gương đặt trên sàn | Mặt sàn và đường thẳng đứng | 1 và −1 |
| Bóng giữa trưa | Mặt sàn và đường thẳng đứng | 1 và 0 |
| Xô nghiêng một chồng giấy | Cạnh đáy | 1 |
| Quay một phần tư vòng | Không có | Không có, trong các số quen thuộc |

Trong gương đặt trên sàn, cây cột đứng thẳng sẽ chúc xuống, nên cây cột có $\lambda=-1$. Giữa trưa, vào ngày mặt trời đứng đúng trên đỉnh đầu, bóng của cây cột chỉ còn một điểm, nên ở đây $\lambda=0$. Cỗ máy ấy không thể làm ngược lại được, vì nhìn một điểm thì không ai biết cây cột từng cao bao nhiêu. Nói chung, một ma trận vuông, tức là có số hàng bằng số cột, có trị riêng $0$ khi và chỉ khi ma trận ấy không có **nghịch đảo**, tức là không có cỗ máy nào trả mọi thứ về như cũ (xem mục 3.3). Nếu một mũi tên nào đó bị ép thành vector $\mathbf 0$, thì từ vector $\mathbf 0$ chẳng ai biết phải trả về mũi tên ấy hay về chính vector $\mathbf 0$. Còn vì sao chỉ có chuyện đó mới làm mất đường về, mục 8.2 sẽ cho thấy.

Chồng giấy bị xô nghiêng chỉ giữ được cạnh đáy, còn mọi đường khác đều ngả đi. Phép quay một phần tư vòng xoay mũi tên nào cũng đúng một góc vuông, nên không mũi tên nào còn ở trên đường thẳng của mình.

## Người ta tìm chúng để làm gì

Biết trị riêng của một mũi tên trong một cỗ máy là biết luôn trị riêng của mũi tên ấy trong nhiều cỗ máy khác. Giả sử tấm bản đồ lại bị kéo thêm một lần nữa, y như lần đầu. Con đường ra ga dài gấp $3$, rồi lại dài gấp $3$ lần nữa. Trong bảng dưới đây, $A^2$ nghĩa là dùng máy $A$ hai lần, còn $I$ là cỗ máy không thay đổi gì.

| Cỗ máy | Mũi tên nhà ga đi đâu | Trị riêng |
|---|---|---:|
| $A$, một mùa đông | (1; 1) → (3; 3) | 3 |
| $A^2$, hai mùa đông | (1; 1) → (3; 3) → (9; 9) | 9 |
| $A+I$, mũi tên cao su cộng mũi tên thật | (1; 1) → (3; 3) + (1; 1) = (4; 4) | 4 |
| $A^{-1}$, trả lại như trước mùa đông | (3; 3) → (1; 1) | 1/3 |

Sau một trăm mùa đông, mũi tên dài gấp $3^{100}$ lần, và chẳng ai phải nhân một trăm ma trận mới biết điều đó. Được như vậy là vì mũi tên không rời đường thẳng của mình, mà trên đường thẳng ấy cỗ máy chỉ còn là một con số.

Hãy xoay một quả địa cầu quanh trục. Các thành phố đều quay theo, nhưng mũi tên từ tâm đến Bắc Cực vẫn nằm yên. Đó là một vector riêng có $\lambda=1$. Cho nên khi có trong tay ma trận của một phép quay trong không gian mà muốn biết trục quay ở đâu, ta tìm mũi tên có trị riêng bằng $1$.

![Hình 7. Xoay một quả địa cầu. Mũi tên đến thành phố dời đi, còn mũi tên nằm dọc trục có trị riêng 1.](figs/07-vi.svg)

Kỹ sư cũng hỏi câu ấy về một thanh dầm bê tông đang chịu tải. Mỗi mẩu nhỏ của dầm bị những mẩu bên cạnh kéo, và theo phần lớn các hướng thì lực kéo ấy xiên lệch. Những hướng mà mẩu bê tông bị kéo thẳng ra hai đầu là vector riêng của một ma trận mô tả các lực ở chỗ đó. Bê tông dễ bị kéo đứt, nên cần có những thanh thép chạy dọc theo hướng bị kéo mạnh nhất.

## Con đường đã đi

![Hình 8. Từ một mũi tên đến trị riêng của nó.](figs/08-vi.svg)

Hội đồng thị trấn quyết định giữ lại tấm bản đồ cao su, vì nó vẫn chỉ đúng hướng hai con đường: đường ra nhà ga và đường ra cầu cũ. Người ta chỉ in thêm mấy dòng chữ nhỏ vào góc:

::: {.verse}
**Mấy dòng chữ nhỏ trên bản đồ cao su**

| Bản đồ bị kéo một chiều,
|     Mũi tên phần lớn ngả xiêu khỏi đường.
| Vài tên vẫn thẳng như thường,
|     Dài ra, ngắn lại, vẫn đường nhà ga.
| Một nhà đúng hướng, thế là
|     Cả con phố ấy thật thà như nhau.
| Số âm, mũi ngoảnh ra sau.
|     Máy quay thì chẳng đường đâu mà tìm.
:::

Alice vẫn chưa bằng lòng. Họ tìm được hai con đường ấy chỉ vì Oliver vội ra ga cho đỡ ngượng. Một cỗ máy lạ thì làm gì có nhà ga. Chẳng lẽ phải thử từng hướng một, hết cả vòng tròn, hay có cách nào bắt những mũi tên ấy tự ra mặt?

## Bí mật toán học

> Cho $A$ là một ma trận vuông. Vector $\mathbf v\ne\mathbf 0$ thỏa mãn $A\mathbf v=\lambda\mathbf v$ gọi là **vector riêng** của $A$, và số $\lambda$ là **trị riêng** ứng với nó.
>
> **Nhân với một số:** nếu $c\ne0$ thì $c\mathbf v$ cũng là vector riêng, với cùng $\lambda$.
>
> **Về số 0:** vector $\mathbf v$ phải khác $\mathbf 0$. Số $\lambda$ có thể bằng $0$, và điều này xảy ra khi và chỉ khi $A$ không có nghịch đảo.
>
> **Những cỗ máy họ hàng:** nếu $A\mathbf v=\lambda\mathbf v$ thì $A^k\mathbf v=\lambda^k\mathbf v$ và $(A+cI)\mathbf v=(\lambda+c)\mathbf v$. Nếu $A$ có nghịch đảo thì $A^{-1}\mathbf v=\dfrac1\lambda\mathbf v$.

Hãy đọc $A\mathbf v=\lambda\mathbf v$ là: "đối với $\mathbf v$, cỗ máy $A$ làm đúng việc mà con số $\lambda$ làm". Như trên, $I$ không thay đổi gì, còn $A^k$ nghĩa là dùng $A$ liền $k$ lần. Ma trận phải vuông, vì chỉ so được mũi tên với kết quả của nó khi cả hai có cùng số tọa độ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Vector riêng | Con đường ra nhà ga | Tìm đường thẳng mà trên đó cỗ máy chỉ là một con số |
| Trị riêng | Con đường dài gấp 3 | Nói điều gì xảy ra trên đường thẳng ấy |
| Phép thử | (2; 1) thành (5; 4), mà 2,5 khác 4 | Thử một mũi tên bằng một lần qua máy, khỏi đo góc |
| Nhân với một số | Mọi nhà trên cùng con đường | Nghĩ đến cả đường thẳng, không phải từng mũi tên |
| Không tính vector $\mathbf 0$ | Người chẳng bao giờ rời tòa thị chính | Nếu tính thì số nào cũng thành trị riêng |
| Trị riêng 0 | Bóng cây cột giữa trưa | Nhận ra cỗ máy không làm ngược lại được |
| Không có đường nào | Phép quay một phần tư vòng | Đừng tưởng máy nào cũng có |

## Thử nghĩ xem

1. Một cỗ máy làm mọi mũi tên dài gấp $5$ lần và không làm lệch mũi tên nào. Những mũi tên nào là vector riêng?
2. Tấm bản đồ cao su bị treo thêm một mùa đông nữa và lại giãn đúng như lần đầu. Cầu cũ bây giờ ở đâu?
3. Oliver bảo rằng $(1;1)$ và $(1;-1)$ đều là vector riêng của $A$, nên tổng của chúng là $(2;0)$ cũng thế. Hãy thử xem cậu nói có đúng không.

::: {.answers}
**Lời giải.** 1. Mọi mũi tên, trừ vector $\mathbf 0$. Mũi tên nào cũng không rời đường thẳng của mình, với trị riêng $5$. 2. Vẫn ở $(1;-1)$. Trị riêng của mũi tên này là $1$, mà $1^2=1$. 3. Cỗ máy đưa $(2;0)$ đến $(4;2)$, không còn trên đường thẳng cũ. Hai mũi tên có trị riêng khác nhau, phần này dài ra nhiều hơn phần kia, nên tổng bị ngả đi.
:::

## Ghi chú lịch sử

**Khói trong lá thuốc.** Năm 1883, nhà toán học người Anh James Joseph Sylvester gọi những con số này là các nghiệm ẩn (latent) của ma trận. Ông giải thích rằng chúng ẩn trong đó như hơi nước ẩn trong nước, như khói ẩn trong lá thuốc. Năm 1904, David Hilbert dùng chữ tiếng Đức *Eigenwerte*, nghĩa là "những giá trị riêng". Người viết tiếng Anh thì nhiều năm liền không thống nhất được, mỗi người gọi một kiểu, rồi cuối cùng giữ nửa đầu của chữ Đức và dịch nửa sau. Tiếng Việt dịch cả hai nửa. Tên nào cũng nói về cùng một thứ: con số lúc nào cũng có sẵn trong cỗ máy, và chỉ lộ ra khi ta tìm đúng mũi tên.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", vần E, MacTutor.*
