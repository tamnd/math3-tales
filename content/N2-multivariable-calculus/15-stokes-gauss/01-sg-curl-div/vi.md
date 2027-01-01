---
title: Guồng nước và cái lồng
form: 2
quote: "Người ta nhìn tôi cũng nhiều rồi, nhưng nhìn suốt cả một vòng bể thì đây là lần đầu."
by: "Con cá hồi, từ trong chảo"
---

Người coi suối đang rán cá hồi thì con mèo ra khơi.

Nhà bà nằm phía dưới sông băng, nơi nhiều dòng suối nhỏ gặp nhau, và việc của bà là trông nom nước. Trước cửa sổ bếp có hai bể nước tròn, mỗi bể rộng bốn mét. Bể thứ nhất là một bể gỗ đặt trên trục cối xay cũ. Dòng suối đẩy cho bể quay từ mùa xuân, đến nay nước trong bể cũng quay theo gỗ, đều như một chiếc đĩa. Bể thứ hai có thành đá đứng yên, và giữa đáy có một cái lỗ. Nước chảy ra qua đó, vừa chảy vừa đi vòng quanh lỗ, càng gần lỗ càng nhanh.

Euclid, con mèo đen, chỉ muốn lại gần con cá thêm một chút. Nó bước lên một cái khay có gắn nút bấc ở dưới, và cái khay rời bờ. Khay trôi trong bể thứ nhất, cách tâm một mét, đi hết một vòng mất khoảng $6{,}28$ lần lật chiếc đồng hồ cát nhỏ của người coi suối. Lúc đầu mũi mèo chỉ vào chảo cá. Sau đó mũi chỉ sang sông băng, sang kho củi, ra con đường mòn, rồi mới trở lại chảo cá. Con mèo có vẻ không hài lòng. Cô bé Alice bèn nhấc cả khay lẫn mèo sang bể thứ hai, cũng đặt cách tâm một mét. Ở chỗ đó nước chảy nhanh đúng bằng bên kia, nên chuyến đi cũng lâu bằng ấy. Nhưng lần này con mèo nhìn thấy chảo cá suốt cả vòng.

![Hình 1. Hai chuyến đi, đều cách tâm một mét. Mũi tên đậm là hướng mũi mèo. Chảo cá ở phía bắc.](figs/01-vi.svg)

| Chiếc khay ở | Bể thứ nhất, mũi mèo chỉ về | Bể thứ hai, mũi mèo chỉ về |
|---|---|---|
| phía đông của tâm | bắc, chảo cá | bắc, chảo cá |
| phía bắc của tâm | tây, sông băng | bắc, chảo cá |
| phía tây của tâm | nam, kho củi | bắc, chảo cá |
| phía nam của tâm | đông, đường mòn | bắc, chảo cá |

Oliver vẫn tưởng nước đi vòng thì vật gì nổi trên nước cũng phải xoay theo. Trước mắt cậu là hai bể nước đều đi vòng, mà chỉ một bể làm con mèo xoay.

## Guồng nhỏ có bốn cánh

Người coi suối không dùng mèo cho việc này. Bà có một cái nút bấc xuyên trên một chiếc que mảnh, quanh nút gắn bốn cánh nhỏ. Bà cắm que thẳng đứng xuống nước, và cái guồng nhỏ xoay sang bên này, xoay sang bên kia, hoặc đứng yên.

Không cần guồng cũng biết được guồng sẽ làm gì. Ở mỗi điểm, nước chảy nhanh chậm thế nào, về hướng nào, ta vẽ một mũi tên. Mỗi điểm một mũi tên như thế gọi là một **trường vector**. Chữ "trường" ở đây không phải là nơi đi học. Bây giờ ta đi một vòng quanh một ô vuông nhỏ trên mặt nước, ngược chiều kim đồng hồ khi nhìn từ trên xuống. Trên mỗi cạnh, ta lấy tốc độ của nước dọc theo lối đi nhân với chiều dài cạnh. Nước chảy xuôi theo ta thì tính dấu cộng, chảy ngược thì tính dấu trừ, chảy cắt ngang thì tính $0$. Cộng cả bốn cạnh lại, ta được tổng quanh mép. Trong sách, tổng này gọi là **lưu số**.

Ở bể thứ nhất, gọi $x$ là số mét về phía đông tính từ tâm, $y$ là số mét về phía bắc. Đơn vị thời gian là một lần lật đồng hồ cát. Tại $(x;y)$, nước chảy theo mũi tên $(-y;x)$. Mũi tên này vuông góc với đoạn nối từ tâm tới đó, và dài đúng bằng đoạn ấy. Lấy ô vuông có góc dưới bên trái ở $(1;\,0{,}5)$ và cạnh $0{,}1$.

| Cạnh của ô vuông | Tốc độ dọc lối đi | Chiều dài | Tích |
|---|---:|---:|---:|
| cạnh nam, đi sang đông | $-0{,}5$ | $0{,}1$ | $-0{,}05$ |
| cạnh đông, đi lên bắc | $1{,}1$ | $0{,}1$ | $+0{,}11$ |
| cạnh bắc, đi sang tây | $0{,}6$ | $0{,}1$ | $+0{,}06$ |
| cạnh tây, đi xuống nam | $-1$ | $0{,}1$ | $-0{,}10$ |
| cả vòng | | | $+0{,}02$ |

![Hình 2. Ô vuông nhỏ trong bể thứ nhất. Mũi tên xanh là nước, mũi tên cam là lối đi. Ở hai cạnh phía ngoài nước chảy nhanh hơn một chút, và chính một chút ấy làm nên kết quả.](figs/02-vi.svg)

Ô vuông có diện tích $0{,}01$, nên tổng quanh mép chia cho diện tích là $0{,}02/0{,}01=2$. Có phải chỉ ở chỗ này mới vậy không? Lấy góc $(a;b)$ và cạnh $h$ bất kỳ. Bốn cạnh cho

$$-b\,h+(a+h)\,h+(b+h)\,h-a\,h=2h^2.$$

Cả $a$ lẫn $b$ đều biến mất. Vậy trên mỗi đơn vị diện tích, chỗ nào trong bể gỗ cũng được $2$, ở sát thành bể hay ở giữa bể cũng thế. Nếu bể quay nhanh gấp $\omega$ lần thì được $2\omega$. Lấy những ô vuông nhỏ dần quanh một điểm, tổng quanh mép chia cho diện tích tiến dần tới một số. Số ấy là **rot** của trường tại điểm đó, nhìn theo chiếc que thẳng đứng. Sách tiếng Anh viết là curl. Còn bản thân cái guồng thì xoay cùng với bể, tức là với tốc độ $\omega$, bằng một nửa của số ấy.

Ở bể thứ hai, tại khoảng cách $r$ nước có tốc độ $1/r$. Lấy một mảnh nhỏ nằm giữa vòng tròn $1$ mét và vòng tròn $1{,}1$ mét, cắt ra bởi một góc $0{,}1$. Cung tròn dài bằng bán kính nhân với góc này. Cung ngoài dài $0{,}11$, nước ở đó chảy xuôi theo ta với tốc độ $1/1{,}1$, nên cho $+0{,}1$. Cung trong dài $0{,}1$, nước chảy ngược với ta ở tốc độ $1$, nên cho $-0{,}1$. Hai cạnh ngắn hướng về phía cái lỗ, nước chỉ cắt ngang qua. Cộng lại được $0$.

![Hình 3. Một mảnh trong bể thứ hai, vẽ to hơn thật rất nhiều. Cung ngoài dài hơn bao nhiêu lần thì nước ở đó chậm hơn bấy nhiêu lần.](figs/03-vi.svg)

Vòng nào không đi quanh lỗ cũng vậy, dù hình dạng thế nào. Với tốc độ $1/r$, mỗi đoạn ngắn của lối đi cho đúng cái góc mà người đi vừa quét được, nếu đứng ở lỗ mà nhìn. Khi người ấy về chỗ cũ, các góc cộng và trừ bù hết cho nhau, còn $0$. Vậy tại mọi điểm trong bể này rot bằng $0$, và cái guồng nhỏ vừa trôi vòng quanh lỗ vừa không hề xoay. Chỉ khi đi một vòng quanh chính cái lỗ thì mới được trọn một vòng góc, tức là $2\pi$. Còn ngay giữa lỗ thì ta không nói được gì, vì ở đó $1/r$ không có giá trị. Một cái lỗ thoát nước thật chỉ theo quy tắc này một cách gần đúng, và sát miệng lỗ thì không theo nữa.

::: {.verse}
**Hai chuyến bè**

| Bể đầu mèo đáp bè chơi,
| Vừa trông thấy cá, cá rời mất ngay.
| Núi qua, kho củi qua đây,
| Một vòng mới lại thấy khay cá vàng.
| Bể sau cũng một vòng sang,
| Mũi mèo chỉ thẳng một đàng tới nơi.
| Bè đi quanh lỗ, bè trôi,
| Mà đầu chẳng ngoảnh, mèo ngồi ngóng ăn.
:::

## Ba cách cầm chiếc que

Trong suối, nước còn chảy lên chảy xuống nữa, nên mỗi mũi tên có ba con số, $\mathbf F=(P;Q;R)$: $P$ về phía đông, $Q$ về phía bắc, $R$ lên cao. Và chiếc que cũng không nhất thiết phải đứng thẳng.

Trước hết cứ để que thẳng đứng. Ở cạnh đông của ô vuông nhỏ, $Q$ khác một chút so với ở cạnh tây. Ta viết $\partial Q/\partial x$ cho tốc độ tăng của $Q$ khi đi về phía đông, tức là đạo hàm riêng theo $x$. Hai cạnh ấy cộng lại cho khoảng $\partial Q/\partial x\cdot h$ nhân với chiều dài $h$. Tương tự, cạnh bắc và cạnh nam cho $-\partial P/\partial y\cdot h\cdot h$, có dấu trừ vì ở cạnh bắc ta đi về phía tây. Chia cho diện tích thì còn $\partial Q/\partial x-\partial P/\partial y$. Chương 13 đã gặp con số này trên một cánh đồng phẳng.

Chữ "khoảng" cần một lời giải thích. Nếu các đạo hàm riêng liên tục thì trên ô vuông nhỏ, trường này chỉ lệch nhiều nhất $\varepsilon h$ so với một trường đơn giản có các đạo hàm riêng không đổi. Ở đây $\varepsilon$ tiến tới $0$ khi ô vuông nhỏ dần. Lối đi dài $4h$, nên tổng lệch nhiều nhất $4\varepsilon h^2$. Chia cho diện tích còn $4\varepsilon$, và phần lệch này tiến tới $0$.

Với hai cách cầm que còn lại, ta cứ theo thứ tự đông, bắc, lên, rồi lại đông. Bàn tay phải giữ hộ ta cái dấu: các ngón tay cong theo chiều đi vòng thì ngón cái chỉ theo chiếc que.

| Que chỉ về phía | Chiều đi vòng | Tổng quanh mép chia diện tích |
|---|---|---|
| lên cao | từ đông sang bắc | $\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}$ |
| đông | từ bắc sang lên cao | $\dfrac{\partial R}{\partial y}-\dfrac{\partial Q}{\partial z}$ |
| bắc | từ lên cao sang đông | $\dfrac{\partial P}{\partial z}-\dfrac{\partial R}{\partial x}$ |

![Hình 4. Cùng một cái guồng nhỏ, cầm theo ba cách. Mũi tên cam cho biết chiều nào tính dấu cộng. Chiếc que là ngón cái của bàn tay phải.](figs/04-vi.svg)

Xếp theo thứ tự đông, bắc, lên cao, ba con số ấy làm thành một mũi tên, và mũi tên này là toàn bộ rot:

$$\operatorname{rot}\mathbf F=\Bigl(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z};\ \frac{\partial P}{\partial z}-\frac{\partial R}{\partial x};\ \frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\Bigr).$$

Với bể gỗ, rot là $(0;0;2)$. Với trường $(z;x;y)$, trong đó càng lên cao nước càng chảy nhanh về phía đông, rot là $(1;1;1)$.

Que có thể chỉ về vô số hướng, sao ba con số lại đủ? Ta hãy cầm que nghiêng theo hướng $(1;1;1)$ trong trường $(z;x;y)$. Thay cho ô vuông, ta đi quanh một tam giác nghiêng có ba góc là $(1;0;0)$, $(0;1;0)$ và $(0;0;1)$. Tam giác này giống như tấm vải căng chéo ở góc nhà, chỗ hai bức tường gặp sàn. Bây giờ cho thêm ba người nữa, một người đi quanh tam giác trên sàn, hai người đi quanh hai tam giác trên tường, tất cả theo chiều khớp với nhau. Mỗi cạnh nằm ở góc nhà được đi hai lần, một lần đi và một lần về, nên hai phần ấy triệt tiêu. Còn lại đúng một vòng quanh tam giác nghiêng.

![Hình 5. Bên trái là tam giác nghiêng ở góc nhà. Bên phải là ba tam giác kia, trải phẳng ra. Các cạnh xám có đi có về, nên chỉ còn lại ba cạnh xanh.](figs/05-vi.svg)

Ba tam giác ấy, mỗi tam giác có diện tích $\frac12$, và rot theo chiếc que của nó là $1$. Nửa hình vuông thì có nửa tổng quanh mép, nên mỗi tam giác cho $\frac12$, và vòng nghiêng cho $\frac32$. Diện tích tam giác nghiêng là $\frac{\sqrt3}2$. Chia ra được $\sqrt3$, khoảng $1{,}73$.

Với các chiếc que nghiêng khác cũng làm như vậy. Gọi $\mathbf n=(n_1;n_2;n_3)$ là mũi tên dài $1$ dọc theo que. Tam giác trên sàn là cái bóng của tam giác nghiêng, và diện tích của bóng bằng $n_3$ lần diện tích tam giác ấy. Hai bức tường nhận hai cái bóng còn lại. Vậy chia cho diện tích, ta được

$$\mathbf n\cdot\operatorname{rot}\mathbf F.$$

Nếu một con số của $\mathbf n$ âm thì tam giác tương ứng được đi theo chiều ngược lại, còn công thức vẫn giữ nguyên. Tích này lớn nhất khi $\mathbf n$ cùng hướng với rot, và khi đó nó bằng độ dài của rot. Một mũi tên mà nói được cả hai điều: cầm que thế nào để guồng xoay nhanh nhất, và nhanh đến đâu.

## Cái lồng

Dụng cụ thứ hai của người coi suối là một cái lồng đan bằng dây thép, hình lập phương nhỏ cạnh $h$. Nước ra vào qua sáu mặt. Ta chỉ tính phần nước xuyên qua mặt lồng: tốc độ theo hướng vuông góc với mặt, nhân với diện tích. Ra là cộng, vào là trừ.

Lấy hai mặt đối nhau. Ở mặt đông, $P$ đưa nước ra, ở mặt tây, $P$ đưa nước vào. Phần chênh là khoảng $\partial P/\partial x\cdot h$ nhân với diện tích $h^2$. Mặt bắc với mặt nam, nắp với đáy cũng thế, lần lượt với $Q$ và $R$. Chia cho thể tích $h^3$, ta còn một con số gọi là **độ phân kỳ**, viết là div:

$$\operatorname{div}\mathbf F=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}.$$

![Hình 6. Cái lồng trong trường (x; y; z). Hai mặt đối nhau được tính cùng một lượt. Nước ra ở bên phải nhiều hơn nước vào ở bên trái.](figs/06-vi.svg)

Nếu số này dương thì nước ra khỏi lồng nhiều hơn nước vào, như thể tại đó có một mạch nước nhỏ. Nếu âm thì nước mất đi ở đó. Độ phân kỳ không có hướng. Mỗi điểm chỉ có một con số.

| Trường | Nước làm gì | rot | div |
|---|---|---|---:|
| $(-y;x;0)$ | quay như bể gỗ | $(0;0;2)$ | $0$ |
| $\dfrac{(-y;x;0)}{x^2+y^2}$ | đi vòng quanh lỗ | $(0;0;0)$, trừ ngay tại lỗ | $0$ |
| $(x;y;z)$ | chạy ra xa tâm | $(0;0;0)$ | $3$ |
| $(z;x;y)$ | trôi thành từng lớp | $(1;1;1)$ | $0$ |

## Con đường đã đi

![Hình 7. Từ con mèo trên khay tới hai con số của một điểm.](figs/07-vi.svg)

Cá đã chín, mà Euclid thì đã ngắm từ xa quá đủ. Người coi suối treo guồng nước và cái lồng lên hai chiếc đinh của chúng. Mỗi thứ chỉ nói được về một chỗ nhỏ. Nhưng bên cạnh còn treo một tấm lưới căng trên một cái vành, mà trong lưới thì có rất nhiều chỗ nhỏ nằm cạnh nhau. Nếu ở mỗi mắt lưới nước xoáy một chút, thì ngoài vành ta nhận thấy gì?

## Bí mật toán học

> Cho $\mathbf F=(P;Q;R)$ là một trường vector có các đạo hàm riêng cấp một tồn tại và liên tục.
>
> **Rot:** $\operatorname{rot}\mathbf F=\Bigl(\dfrac{\partial R}{\partial y}-\dfrac{\partial Q}{\partial z};\ \dfrac{\partial P}{\partial z}-\dfrac{\partial R}{\partial x};\ \dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}\Bigr)$, một vector tại mỗi điểm.
>
> **Độ phân kỳ:** $\operatorname{div}\mathbf F=\dfrac{\partial P}{\partial x}+\dfrac{\partial Q}{\partial y}+\dfrac{\partial R}{\partial z}$, một số tại mỗi điểm.
>
> **Guồng nước cho biết:** với vector đơn vị $\mathbf n$, lưu số quanh một vòng phẳng nhỏ vuông góc với $\mathbf n$, chia cho diện tích của vòng, tiến tới $\mathbf n\cdot\operatorname{rot}\mathbf F$ khi vòng co về điểm ấy.
>
> **Cái lồng cho biết:** lượng chảy ra khỏi một hình lập phương nhỏ, chia cho thể tích, tiến tới $\operatorname{div}\mathbf F$ khi hình lập phương co về điểm ấy.

Ký hiệu $\partial Q/\partial x$ là đạo hàm riêng: $Q$ thay đổi nhanh thế nào khi chỉ có $x$ thay đổi. Nhiều sách viết $\nabla\times\mathbf F$ cho rot và $\nabla\cdot\mathbf F$ cho độ phân kỳ. Ở đây $\nabla$ thay cho ba ký hiệu $\bigl(\frac{\partial}{\partial x};\frac{\partial}{\partial y};\frac{\partial}{\partial z}\bigr)$, rồi ta nhân theo quy tắc của tích có hướng và của tích vô hướng. Chiều đi vòng và vector $\mathbf n$ gắn với nhau theo quy tắc bàn tay phải.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng quanh mép | Đi quanh một ô vuông nhỏ, đếm nước chảy dọc lối đi | Biết nước có làm guồng xoay không |
| Rot là một mũi tên | Ba cách cầm chiếc que | Từ ba con số biết độ xoáy quanh mọi trục |
| Đi vòng khác với xoay | Con mèo nhìn thấy cá suốt cả vòng | Khỏi nhầm một chuyến đi vòng với rot |
| Cạnh có đi có về | Tấm vải căng ở góc nhà | Từ ba chiếc que thẳng suy ra chiếc que nghiêng |
| Độ phân kỳ | Cái lồng và các mặt đối nhau | Tìm chỗ có gì sinh ra hoặc mất đi |

## Thử nghĩ xem

1. Trong một con kênh thẳng, tại $(x;y)$ nước chảy theo mũi tên $(0;x)$: tất cả đều chảy lên bắc, càng về phía đông càng nhanh. Không có gì đi vòng cả. Cái guồng nhỏ sẽ làm gì?
2. Người coi suối lật ngược chiếc que, rồi lại nhìn dọc theo nó như trước. Con số của guồng thay đổi thế nào, còn con số của lồng thì sao?
3. Trong trường $(-x;-y;0)$, mọi dòng nước đều chảy về trục giữa. Dụng cụ nào nhận ra điều đó, và với con số nào?

::: {.answers}
**Lời giải.** 1. Ở đây $\partial Q/\partial x-\partial P/\partial y=1-0=1$, nên guồng xoay ngược chiều kim đồng hồ. Cánh ở phía đông bị đẩy mạnh hơn cánh ở phía tây. Nước không cần đi vòng quanh cái gì mà vẫn làm guồng xoay được. 2. Khi thay $\mathbf n$ bằng $-\mathbf n$, số $\mathbf n\cdot\operatorname{rot}\mathbf F$ đổi dấu: vẫn cái guồng ấy, nhìn từ đầu que bên kia thì thấy xoay theo chiều ngược lại. Cái lồng không có que cũng không có hướng, nên con số của nó giữ nguyên. 3. Cái lồng, với $-1-1+0=-2$: nước vào nhiều hơn nước ra. Rot là $(0;0;0)$, nên guồng đứng yên.
:::

## Ghi chú lịch sử

**Một cái tên cho nhà toán học thuần túy.** Ngày 7 tháng 11 năm 1870, James Clerk Maxwell viết thư cho bạn là Peter Guthrie Tait để nhờ đặt tên. Cho phần xoay, ông thử chữ "twist", nhưng chữ ấy làm người ta nghĩ tới cái đinh vít. Chữ "twirl" thì không dính tới đinh vít, và ông thấy cũng đủ sinh động, có điều e là hơi hiếu động đối với các nhà toán học thuần túy. Vì nể Cayley, ông viết, có lẽ nên gọi là "curl". Trong cuốn sách năm 1873 ông rụt rè đề nghị chữ này, và nó ở lại trong tiếng Anh. Với con số kia, ông nhìn phần đi vào và gọi là độ hội tụ. Năm 1878 William Kingdon Clifford đổi dấu lại, nên ngày nay ta nói độ phân kỳ.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C) và (D)", MacTutor History of Mathematics.*
