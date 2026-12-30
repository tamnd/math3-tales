---
title: Người kéo xe vô ích
form: 2
---

Bỏ cuộc đầu tiên là con ngựa. Rồi ông chủ xe táo cũng bỏ cuộc, ngồi xuống bãi cỏ, lấy một quả táo của chính mình ra ăn. Chiếc xe đứng trên con đường làng ngay dưới gác xép nhà giáo sư, một bánh lọt sâu xuống rãnh. Xe phải đi tới, dọc theo con đường, mà xe thì không muốn.

Giáo sư Abel mang ra một sợi dây. Ông buộc dây vào xe rồi cầm đầu kia bước đi, nhưng không đi dọc đường mà rẽ thẳng ra cánh đồng bên cạnh. Đến đó ông quay lại, tì hai chân xuống bùn và kéo. Ông kéo hết sức mình, vẻ mặt hết sức trang nghiêm. Chiếc xe không nhích được lấy bằng một hạt táo.

![Hình 1. Sợi dây vuông góc với con đường.](figs/01-vi.svg)

::: {.verse}
**Giáo sư giúp một tay**

| Giáo sư Abel đứng
| Thẳng như một cây thông,
| Nắm thật chặt sợi dây
| Kéo ra phía cánh đồng.
|
| Con đường đi thẳng tới,
| Dây lại kéo sang bên.
| Xe táo nhìn theo mãi,
| Không buồn nhích bánh lên.
|
| Mũ rơi, giày lún đất,
| Sức chẳng giữ chút nào.
| Kéo khỏe nhất làng đấy,
| Mà hướng kéo ra sao?
:::

Ông chủ xe hỏi nhỏ xem cụ già có bị ốm không. Ông không ốm. Ông muốn cho hai bạn nhỏ thấy một điều, và để làm việc đó ông đã mặc chiếc quần đẹp thứ nhì của mình. Oliver xưa nay vẫn nghĩ kéo mạnh tức là giúp được nhiều. Vậy mà đây là một cú kéo rất mạnh chẳng giúp được gì. Trong một cú kéo, có bao nhiêu là dọc theo con đường?

## Cái bóng của sợi dây

Alice vẽ bản đồ con đường lên giấy kẻ ô. Con đường đi theo mũi tên $\mathbf u=(4;2)$. Cô bé buộc sợi dây thứ hai vào xe và kéo khéo hơn giáo sư một chút, với $\mathbf v=(1;3)$.

Giả sử có ánh sáng chiếu vuông góc xuống con đường như trong Hình 2. Khi ấy sợi dây in bóng lên mặt đường. Cái bóng cho biết sợi dây vươn được bao xa theo hướng con đường, và đó chính là phần sức kéo giúp được chiếc xe. Phần còn lại đi ngang qua đường, chỉ ép bánh xe vào thành rãnh.

![Hình 2. Sợi dây v, cái bóng p trên đường, và phần còn lại vuông góc với đường.](figs/02-vi.svg)

Cái bóng của $\mathbf v$ trên đường thẳng chứa $\mathbf u$ gọi là **hình chiếu** của $\mathbf v$ lên $\mathbf u$, ta viết là $\mathbf p$. Trên bản đồ có thể lấy thước mà đo. Còn muốn tính, trước hết ta phải biết cách chỉ nhìn những con số mà nhận ra hai mũi tên vuông góc.

## Góc vuông viết bằng số

Định lý Pythagoras cho ta cách ấy. Vẽ $\mathbf u=(u_1;u_2)$ và $\mathbf v=(v_1;v_2)$ từ cùng một điểm. Cạnh thứ ba của tam giác đi từ ngọn của $\mathbf u$ đến ngọn của $\mathbf v$, tức là $\mathbf v-\mathbf u$. Hai mũi tên vuông góc khi và chỉ khi bình phương cạnh thứ ba bằng tổng bình phương hai cạnh kia. Ta khai triển bình phương cạnh thứ ba:

$$(v_1-u_1)^2+(v_2-u_2)^2=(u_1^2+u_2^2)+(v_1^2+v_2^2)-2\,(u_1v_1+u_2v_2)$$

Hai dấu ngoặc đầu tiên ở vế phải là bình phương hai cạnh kia. Vậy mọi chuyện do dấu ngoặc cuối quyết định. Nếu dấu ngoặc ấy bằng 0 thì hệ thức Pythagoras đúng và góc là góc vuông. Nếu khác 0 thì hệ thức sai và góc không vuông. Dấu ngoặc này quan trọng đến mức cần có tên. Đó là **tích vô hướng** của hai vector:

$$\mathbf u\cdot\mathbf v=u_1v_1+u_2v_2$$

![Hình 3. Hai tam giác. Tích vô hướng cho biết hệ thức Pythagoras lệch đi bao nhiêu. Con số bên mỗi cạnh là bình phương độ dài của cạnh ấy.](figs/03-vi.svg)

Với con đường và sợi dây của Alice, $\mathbf u\cdot\mathbf v=4\cdot1+2\cdot3=10$. Số này khác 0 nên không có góc vuông. Với sợi dây của giáo sư, có hướng $(-1;2)$, kết quả là $4\cdot(-1)+2\cdot2=0$.

Oliver viết kết quả cho sợi dây của Alice thành $(4;6)$, mỗi chỗ một tích, và định vẽ mũi tên ấy lên bản đồ. Nhưng còn phải cộng hai tích ấy lại nữa. Tích vô hướng của hai mũi tên không phải là mũi tên. Đó là một con số, vì thế mới có tên là vô hướng.

Bình phương độ dài cũng là một tích vô hướng, vì $\mathbf u\cdot\mathbf u=u_1^2+u_2^2=\|\mathbf u\|^2$. Và vì các thành phần chỉ là những con số, ta có thể khai triển dấu ngoặc với tích vô hướng như thường lệ.

## Cái bóng dài bao nhiêu?

Cái bóng nằm trên con đường, nên cái bóng là một bội của $\mathbf u$. Ta viết cái bóng là $t\,\mathbf u$, với $t$ là con số còn phải tìm. Phần còn lại của sợi dây là $\mathbf v-t\,\mathbf u$, và phần này phải vuông góc với $\mathbf u$. Vậy tích vô hướng của phần này với $\mathbf u$ bằng 0:

$$\mathbf u\cdot(\mathbf v-t\,\mathbf u)=\mathbf u\cdot\mathbf v-t\,(\mathbf u\cdot\mathbf u)=0,\qquad\text{suy ra}\qquad t=\frac{\mathbf u\cdot\mathbf v}{\mathbf u\cdot\mathbf u}=\frac{10}{20}=\frac12$$

Cái bóng bằng một nửa $\mathbf u$, tức là $\mathbf p=(2;1)$. Phần còn lại là $(1;3)-(2;1)=(-1;2)$. Đây chính là hướng sợi dây của giáo sư, và ông đã chọn hướng ấy rất kỹ. Bóng sợi dây của ông trên đường là vector $\mathbf 0$.

Tính sẽ ngắn hơn nếu trước hết ta chia $\mathbf u$ cho độ dài $\sqrt{20}$ của chính $\mathbf u$. Ta được một mũi tên cùng hướng, có độ dài 1, gọi là **vector đơn vị**. Lấy tích vô hướng của $\mathbf v$ với vector đơn vị này thì được ngay độ dài cái bóng: $10/\sqrt{20}\approx2{,}24$, đúng bằng độ dài của $(2;1)$.

## Góc làm được gì

Trong Hình 2 có một tam giác vuông. Sợi dây là cạnh huyền, còn cái bóng là cạnh kề với góc $\theta$ giữa sợi dây và con đường. Trong tam giác vuông, **côsin** của một góc bằng cạnh kề chia cho cạnh huyền. Vậy cái bóng dài $\|\mathbf v\|\cos\theta$, và kết quả của mục trước cho ta

$$\mathbf u\cdot\mathbf v=\|\mathbf u\|\,\|\mathbf v\|\cos\theta$$

Khi góc lớn hơn 90°, cái bóng ngả về phía sau. Côsin lúc ấy là số âm, và công thức vẫn đúng. Với sợi dây của Alice, $\cos\theta=10/(\sqrt{20}\cdot\sqrt{10})\approx0{,}707$, nên góc bằng 45°. Sách giáo khoa phổ thông thường lấy công thức có côsin này làm định nghĩa của tích vô hướng, rồi mới suy ra cách tính theo thành phần.

Bây giờ ta lấy cùng một lực kéo 100 niutơn và đặt theo năm hướng:

| Góc với con đường | Côsin | Phần dọc theo đường | Chiếc xe được gì |
|---:|---:|---:|---|
| 0° | 1 | 100 | Toàn bộ sức kéo giúp xe |
| 45° | 0,707 | 70,7 | Phần lớn sức kéo giúp xe |
| 90° | 0 | 0 | Không được gì, như khi giáo sư kéo |
| 135° | −0,707 | −70,7 | Bị giữ lại một phần |
| 180° | −1 | −100 | Toàn bộ sức kéo giữ xe lại |

![Hình 4. Cùng một lực kéo theo năm hướng. Vạch dày trên mặt đường là cái bóng.](figs/04-vi.svg)

Chỉ riêng dấu của tích vô hướng đã cho biết nhiều điều. Dấu dương nghĩa là góc nhỏ hơn 90°, bằng 0 nghĩa là góc vuông, dấu âm nghĩa là góc lớn hơn 90°. Vector $\mathbf 0$ thì không có hướng, nên chẳng làm thành góc với vector nào cả. Tích vô hướng của $\mathbf 0$ với mọi vector đều bằng 0, và người ta quy ước rằng $\mathbf 0$ **vuông góc** với mọi vector.

## Không cái bóng nào dài hơn sợi dây

Khi ánh sáng chiếu vuông góc xuống đường, vật in bóng không bao giờ ngắn hơn cái bóng. Cái bóng là một cạnh góc vuông, còn vật là cạnh huyền, mà cạnh huyền bao giờ cũng dài nhất. Vậy $\cos\theta$ nằm giữa $-1$ và $1$, và với mọi vector ta có

$$|\mathbf u\cdot\mathbf v|\le\|\mathbf u\|\,\|\mathbf v\|$$

Đây là **bất đẳng thức Cauchy-Schwarz**. Hai vế chỉ bằng nhau khi hai mũi tên cùng phương, hoặc khi có một vector là $\mathbf 0$.

![Hình 5. Sợi dây quay quanh một điểm. Không lúc nào cái bóng dài hơn sợi dây.](figs/05-vi.svg)

Bất đẳng thức này giải quyết luôn chuyện hai người khổng lồ từng kéo bức tượng bằng hai sợi dây. Ta đã thấy tổng hai lực của họ không bao giờ dài hơn hai độ dài cộng lại, vì đường thẳng ngắn hơn đường gấp khúc. Bây giờ ta tính được điều đó:

$$\|\mathbf u+\mathbf v\|^2=\|\mathbf u\|^2+2\,\mathbf u\cdot\mathbf v+\|\mathbf v\|^2\le\|\mathbf u\|^2+2\,\|\mathbf u\|\,\|\mathbf v\|+\|\mathbf v\|^2=\bigl(\|\mathbf u\|+\|\mathbf v\|\bigr)^2$$

Vậy $\|\mathbf u+\mathbf v\|\le\|\mathbf u\|+\|\mathbf v\|$. Đây là **bất đẳng thức tam giác**: một cạnh của tam giác không bao giờ dài hơn hai cạnh kia cộng lại.

## Tích vô hướng dùng vào việc gì

Kỹ sư lấy tích vô hướng của lực với quãng đường và gọi kết quả là **công**. Nếu lực $\mathbf F$ làm chiếc xe dời đi một đoạn $\mathbf d$ thì công là $\mathbf F\cdot\mathbf d$. Giáo sư đã kéo rất vất vả, nhưng công ông làm được trên chiếc xe bằng 0.

Tích vô hướng còn so sánh được những thứ chẳng dính gì đến sức kéo. Lấy ba bức thư, đếm xem trong mỗi thư chữ "táo" và chữ "dây" xuất hiện mấy lần. Mỗi bức thư khi ấy là một vector:

| Thư | "táo" | "dây" | Vector | Côsin với thư thứ nhất |
|---|---:|---:|---|---:|
| Thứ nhất | 4 | 2 | $(4;2)$ | 1 |
| Thứ hai | 8 | 4 | $(8;4)$ | 1 |
| Thứ ba | 1 | 3 | $(1;3)$ | 0,71 |

Thư thứ hai chỉ dài hơn thư thứ nhất, còn vẫn nói về những thứ ấy theo cùng một tỉ lệ. Thư thứ ba chủ yếu nói về dây. Vậy côsin cho biết hai danh sách gần cùng hướng đến mức nào, bất kể chúng dài hay ngắn. Các máy tìm kiếm dùng cách này để so văn bản, mỗi từ ứng với một thành phần.

Vậy trong một cú kéo, có bao nhiêu là dọc theo con đường? Đúng bằng cái bóng của sợi dây. Ông chủ xe lau tay, và mọi người cùng ra phía trước xe. Lần này giáo sư kéo dây dọc theo con đường, với góc 0°. Ông chủ xe, Oliver và Alice cũng làm như thế. Bánh xe leo lên khỏi rãnh, và mười một quả táo lăn xuống ruộng.

![Hình 6. Vẫn những người ấy, vẫn sức ấy, nhưng bây giờ bóng dài bằng dây.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ một cú kéo vô ích đến góc giữa hai mũi tên.](figs/07-vi.svg)

Alice đi nhặt táo, và giữa quả thứ bảy với quả thứ tám cô nghĩ ra mấy câu cuối của bài thơ:

::: {.verse}
**Cái bóng nói gì**

| Số đầu nhân với số đầu,
|     Số sau nhân với số sau, cộng vào.
| Ra con số, chẳng mũi nào.
|     Số dương thì bánh lăn vào đúng nơi.
|
| Số âm, kéo ngược mất rồi.
|     Bằng 0, vuông góc, xe ngồi im ru.
| Dẫu cho kéo đến mùa thu,
|     Sức dồn vuông góc, công phu cũng hoài.
|
| Bóng dây in xuống đường, ai
|     Đo xem có lúc nào dài hơn dây?
:::

Lúc cô đứng thẳng dậy, trên nền trời chiều có hai vệt trắng đang dài dần ra. Hai chiếc máy bay để lại hai vệt ấy, và hai vệt sắp cắt nhau ngay phía trên ống khói. Oliver bỏ quả táo xuống. Hai chiếc máy bay có đâm vào nhau không? Và làm sao viết được cả một đường thẳng trên trời, khi đường thẳng không có điểm cuối?

## Bí mật toán học

> Cho $\mathbf u$ và $\mathbf v$ là hai vector trong $\mathbb R^2$ hoặc $\mathbb R^3$.
>
> **Tích vô hướng:** $\mathbf u\cdot\mathbf v=u_1v_1+u_2v_2$ trong mặt phẳng, và $u_1v_1+u_2v_2+u_3v_3$ trong không gian. Đây là một con số.
>
> **Độ dài:** $\|\mathbf u\|=\sqrt{\mathbf u\cdot\mathbf u}$. Nếu $\mathbf u\neq\mathbf 0$ thì $\mathbf u/\|\mathbf u\|$ là **vector đơn vị**.
>
> **Góc:** nếu cả hai vector đều khác $\mathbf 0$ thì $\cos\theta=\dfrac{\mathbf u\cdot\mathbf v}{\|\mathbf u\|\,\|\mathbf v\|}$.
>
> **Vuông góc:** $\mathbf u\cdot\mathbf v=0$.
>
> **Hình chiếu của v lên u:** nếu $\mathbf u\neq\mathbf 0$ thì $\mathbf p=\dfrac{\mathbf u\cdot\mathbf v}{\mathbf u\cdot\mathbf u}\,\mathbf u$, và $\mathbf v-\mathbf p$ vuông góc với $\mathbf u$.
>
> **Cauchy-Schwarz:** $|\mathbf u\cdot\mathbf v|\le\|\mathbf u\|\,\|\mathbf v\|$. **Bất đẳng thức tam giác:** $\|\mathbf u+\mathbf v\|\le\|\mathbf u\|+\|\mathbf v\|$.

Dấu chấm trong $\mathbf u\cdot\mathbf v$ là dấu của tích vô hướng. Chữ $\theta$ là một chữ cái Hy Lạp, đọc là têta, dùng để chỉ góc giữa hai mũi tên. Góc này nằm trong khoảng từ 0° đến 180°.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích vô hướng | Hai mũi tên cho một con số | Biết một cú kéo giúp, cản hay không làm gì |
| Góc vuông | Giáo sư đứng bên đường, tích vô hướng bằng 0 | Nhận ra góc vuông mà không cần vẽ |
| Hình chiếu | Bóng của sợi dây trên đường | Lấy ra phần đi theo một hướng |
| Vector đơn vị | Mũi tên có độ dài 1 | Giữ lại hướng, bỏ qua độ dài |
| Côsin | Cái bóng chia cho sợi dây | Tìm góc từ những con số, so sánh hai danh sách |
| Cauchy-Schwarz | Sợi dây quay và cái bóng | Biết tích vô hướng lớn nhất được bao nhiêu |

## Thử nghĩ xem

1. Hai mũi tên $(3;4)$ và $(8;-6)$ bắt đầu từ cùng một điểm. Góc giữa chúng là bao nhiêu?
2. Một lực kéo 50 niutơn làm với con đường góc 60°, biết $\cos60^\circ=\tfrac12$. Bao nhiêu trong đó giúp được chiếc xe? Hai lực kéo như thế, mỗi bên đường một lực, có giúp nhiều hơn một lực 50 niutơn kéo thẳng về phía trước không?
3. Tích vô hướng của hai mũi tên là 12, độ dài của chúng là 3 và 4. Ta biết gì về hai mũi tên ấy?

::: {.answers}
**Lời giải.** 1. $3\cdot8+4\cdot(-6)=0$, vậy góc giữa chúng là góc vuông. 2. Một nửa, tức là 25 niutơn. Hai lực như thế cho 25 và 25 dọc theo đường, cộng lại là 50, vừa bằng một lực kia. Hai phần ngang đường ngược hướng nhau nên triệt tiêu. 3. Hai độ dài cho $3\cdot4=12$, vậy tích vô hướng đã lớn hết mức. Côsin bằng 1, và hai mũi tên cùng hướng.
:::

## Ghi chú lịch sử

**Con ngựa bên bờ kênh.** Suốt một thời gian dài, thuyền trên kênh đào do ngựa đi trên bờ kéo. Con ngựa không bao giờ ở ngay trước mũi thuyền, nên trong mỗi cú kéo có một phần đi ngang, về phía bờ. Ở cầu máng Pontcysyllte xứ Wales, người ta còn kể lại cách xử lý của những người lái thuyền. Họ buộc dây vào một cột ngắn đặt lùi về sau mũi thuyền. Nếu buộc ngay vào mũi thì thuyền cứ liên tục bị kéo vào bờ. Dây dài thì góc nhỏ, và côsin gần bằng 1. Một con ngựa kéo được cả chiếc thuyền chở đầy, nặng 30 tấn.

*Nguồn: Pontcysyllte Aqueduct and Canal World Heritage Site, "Horses".*

**Người bị thiếu tên.** Bất đẳng thức mang tên một người Pháp, Augustin-Louis Cauchy, và một người Đức, Hermann Schwarz. Nhưng năm 1859, Viktor Bunyakovsky, một người Nga từng học ở Paris, đã in dạng dành cho tích phân. Đó là hai mươi lăm năm trước Schwarz. Trong một số sách, tên ông đứng giữa hai tên kia. Cả ba người nói cùng một điều về những loại vector khác nhau: cái bóng không bao giờ dài hơn vật in bóng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Viktor Yakovlevich Bunyakovsky", MacTutor, Đại học St Andrews.*
