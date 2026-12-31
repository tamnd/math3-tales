---
title: Khe hở trên đường ray
form: 2
quote: "Số nào có trên đời tôi cũng kê một thanh tà vẹt rồi. Tiếng kêu ấy chắc là do bánh xe."
by: "Người đặt ray"
---

*Cạch.*

Tiếng kêu nhỏ thôi, mà Oliver thấy tiếc ngay. Cậu và cô bé Alice đang đứng trên một chiếc xe goòng, trên tuyến đường sắt mới, và cậu vừa giải thích cho cô vì sao tuyến đường này hoàn hảo. Thanh ray bắt đầu ở cổng, tại số $0$. Cách đó năm mét là số $1$, thêm năm mét nữa là số $2$. Dưới mỗi phân số có một thanh tà vẹt, mỏng đến mức chỉ nghĩ ra được chứ không nhìn thấy. Giữa hai thanh nào cũng còn một thanh nữa, như hôm thứ Năm đã thấy. Vậy thì chẳng có khe hở ở đâu cả, cậu nói, và đúng lúc ấy bánh xe kêu lên.

Hai bạn đẩy xe lùi lại. *Cạch.* Vẫn chỗ ấy, đâu đó giữa $1$ và $2$. Ở Vương quốc Vì Sao, bánh xe kêu ở chỗ nào có một câu hỏi đang chờ.

Trên một đường mà giữa hai chỗ nào cũng luôn còn một chỗ nữa thì có thể thiếu cái gì?

![Hình 1. Những thanh tà vẹt đầu tiên giữa 1 và 2. Người đặt ray đã đặt cả những thanh còn lại, nhưng không ai vẽ hết được.](figs/01-vi.svg)

## Chỗ bánh xe kêu

Từ sáng, Alice đã mang theo một câu hỏi: đường chéo của một hình vuông dài bao nhiêu? Cô vạch một hình vuông bên thanh ray, có một cạnh kéo từ $0$ đến $1$. Cô căng một sợi chỉ theo đường chéo, giữ một đầu ở $0$, rồi quay đầu kia xuống thanh ray. Đầu chỉ chạm ray đúng chỗ bánh xe vừa kêu.

Sợi chỉ dài bao nhiêu? Hãy ghép bốn hình vuông như thế lại, rồi kẻ trong mỗi hình một đường chéo, sao cho bốn đường chéo làm thành một hình vuông mới. Hình vuông mới chứa bốn nửa hình vuông, tức là có diện tích $2$. Vậy bình phương của sợi chỉ là $2$: độ dài của nó nhân với chính độ dài ấy thì được $2$.

![Hình 2. Đường chéo quay xuống thanh ray. Bên phải, bốn nửa hình vuông ghép thành một hình vuông có diện tích 2.](figs/02-vi.svg)

Mà con số này thì Alice và Oliver đã gặp rồi. Ở Chương 3, một phân số có bình phương bằng $2$ được mời vào rất lịch sự, rồi tự loại mình. Giả sử $\frac mn$ đã tối giản và có bình phương bằng $2$. Khi đó $m\cdot m=2\cdot n\cdot n$. Vậy $m\cdot m$ chẵn, và $m$ cũng chẵn, vì lẻ nhân lẻ thì ra lẻ. Ta viết $m=2k$. Khi đó $4\cdot k\cdot k=2\cdot n\cdot n$, nên $n\cdot n=2\cdot k\cdot k$, và $n$ cũng chẵn, vì đúng lý do ấy. Nhưng thế thì $\frac mn$ chưa tối giản. Không phân số nào có bình phương bằng $2$. Ở chỗ kêu không có thanh tà vẹt nào, và cũng không thể mang thanh nào tới.

Đó không phải là chỗ duy nhất như vậy. Hãy gập đôi sợi chỉ. Bây giờ đầu chỉ nằm giữa $0$ và $1$, và bình phương của nó là $\frac12$. Ở đó cũng không có thanh tà vẹt nào, vì hai lần một phân số là một phân số, và nếu vậy thì cả sợi chỉ cũng có một thanh. Một phần ba sợi chỉ, một phần tư sợi chỉ, cứ thế, cho thêm những chỗ khác, nhiều vô tận. Vậy sao bánh xe chỉ kêu một lần? Ở vương quốc này, nó kêu vì câu hỏi mà ai đó mang theo, và Alice mang theo đúng câu này. Những chỗ kia thì chưa có ai hỏi tới.

## Khe hở rộng bao nhiêu?

Người đặt ray không lo. Vá khe hở là nghề của ông. Ông muốn lấy thanh tà vẹt cuối cùng ở bên trái khe và thanh đầu tiên ở bên phải khe, rồi bắc một tấm sắt qua. Ông chỉ hỏi hai con số ấy là bao nhiêu.

Oliver đi tìm. Số $2$ nằm bên phải chỗ kêu, vì $2\cdot2$ lớn hơn $2$. Rồi cậu dùng một mẹo với hình chữ nhật. Nếu $b$ quá lớn thì $\frac2b$ quá nhỏ, vì hai số ấy là hai cạnh của một hình chữ nhật có diện tích $2$: $b\cdot\frac2b=2$. Vậy chỗ kêu nằm giữa chúng. Khi đó điểm chính giữa của hai số là một chỗ tốt hơn $b$. Cậu lăn xe tới đó, rồi lại làm y như vậy:

$$\text{chỗ tiếp theo}=\frac12\cdot\left(b+\frac2b\right)$$

Bắt đầu từ $2$, số đi cặp là $1$, và điểm chính giữa là $\frac32$. Sau lần lăn đầu tiên này, chỗ kêu nằm giữa $\frac43$ và $\frac32$, và đoạn ray ấy dài 83 xăng-ti-mét. *Hãy đoán xem sau hai lần lăn nữa, đoạn ấy dài bằng một bước chân, bằng bề ngang ngón tay cái, hay mảnh hơn sợi tóc?*

::: {.play #rolling-wheel}
![Hình 3. Lúc bắt đầu. Xe đứng ở 2, và số đi cặp với 2 là 1. Chỗ kêu nằm đâu đó ở giữa.](figs/03-vi.svg)

Trên giấy: số đi cặp với $\frac32$ là $\frac43$, vì $\frac32\cdot\frac43=2$. Điểm chính giữa của $\frac32$ và $\frac43$ là $\frac12\cdot\frac{9+8}6$. Hãy tính ra, tìm số đi cặp với kết quả, rồi lấy hiệu của hai số. Đoạn ray từ 0 đến 1 dài 5 mét.
:::

| Số lần lăn | Xe đứng ở $b$ | Số đi cặp $\frac2b$ | Đoạn ray giữa hai số dài |
|---:|---:|---:|---:|
| 0 | $2$ | $1$ | 5 m |
| 1 | $\frac32$ | $\frac43$ | 83 cm |
| 2 | $\frac{17}{12}$ | $\frac{24}{17}$ | 2,5 cm |
| 3 | $\frac{577}{408}$ | $\frac{816}{577}$ | 0,02 mm |

Sau ba lần lăn, đoạn ray mảnh hơn một sợi tóc. Vậy mà xe vẫn chưa tới nơi. Bình phương của $\frac{577}{408}$ là $\frac{332929}{166464}$, mà hai lần mẫu số là $332928$. Tử số thừa ra đúng một đơn vị.

## Không có số đầu, cũng không có số cuối

Oliver tin chắc lăn thêm vài lần nữa là xong. Alice thì nhìn kỹ lại cái mẹo. Vì sao xe không bao giờ nhảy qua chỗ kêu?

Hãy xem lần lăn thứ hai. Hai số khi ấy là $\frac32$ và $\frac43$. Điểm chính giữa là $\frac{17}{12}$, và mỗi số cách điểm ấy $\frac1{12}$. Vậy $\frac32=\frac{17}{12}+\frac1{12}$ và $\frac43=\frac{17}{12}-\frac1{12}$. Tích của chúng là $2$, và nhân ra thì được

$$2=\left(\frac{17}{12}+\frac1{12}\right)\cdot\left(\frac{17}{12}-\frac1{12}\right)=\left(\frac{17}{12}\right)^2-\left(\frac1{12}\right)^2.$$

Bình phương của điểm chính giữa lớn hơn $2$, và phần hơn là bình phương của khoảng cách. Ở đây không có chỗ nào cần đến riêng những con số này. Nếu $b$ nằm bên phải chỗ kêu, thì $\frac2b$ nằm bên trái, điểm chính giữa gần hơn $b$, và điểm chính giữa vẫn còn ở bên phải.

![Hình 4. Bên trái là một hình chữ nhật có diện tích 2. Hãy cắt dải sẫm, rộng 1/12, rồi đặt lên trên. Ta được hình vuông bên phải nhưng thiếu ô nhỏ ở góc. Vậy hình vuông lớn hơn 2 đúng một ô ấy.](figs/04-vi.svg)

Vậy với *mỗi* phân số bên phải chỗ kêu, luôn có một phân số khác gần hơn. **Bên phải khe hở không có phân số đầu tiên.** Bên trái cũng không có phân số cuối cùng. Hãy lấy $\frac43$ làm ví dụ. Số đi cặp $\frac32$ nằm bên phải chỗ kêu. Từ đó lăn một lần thì tới $\frac{17}{12}$, vẫn ở bên phải, và số đi cặp với chỗ này là $\frac{24}{17}$. Số ấy lại nằm bên trái, và lớn hơn $\frac43$. Với mọi phân số dương $q$ bên trái chỗ kêu, ta cũng làm như thế: lấy số đi cặp, lăn một lần, rồi lại lấy số đi cặp. Lần lăn làm cho số ở bên phải nhỏ đi, mà số nhỏ hơn thì có số đi cặp lớn hơn, vì tích phải luôn là $2$.

![Hình 5. Hai hàng số khép dần về chỗ kêu. Đường dưới phóng to đoạn từ 1,39 đến 1,43 của đường trên.](figs/05-vi.svg)

Người đặt ray không nhận được con số nào để cắt tấm sắt.

::: {.verse}
**Không có cuối, không có đầu**

| Hỏi thăm bên trái khe này:
| "Bạn ơi, bạn đứng ở đây cuối à?"
| "Thưa không, nhìn kỹ kia mà:
| Gần khe hơn nữa vẫn là có ai."
|
| Sang bên phải, hỏi hàng dài:
| "Bạn là số một, đứng ngoài sát khe?"
| "Thưa không, xin bạn lắng nghe:
| Gần khe hơn nữa có bè bạn tôi."
|
| Không đầu, không cuối, thế thôi,
| Khe không thấy mép, xe rồi lại kêu.
:::

## Bến ở số 1 không kêu

Oliver thử một lối thoát cuối cùng. Nếu cứ thiếu thanh tà vẹt cuối cùng là có khe hở, thì đường ray chỗ nào cũng hở. Hãy lấy tất cả các phân số nhỏ hơn $1$. Trong đó không có số cuối cùng, tức là không có số lớn nhất, vì điểm chính giữa số ấy và $1$ còn đứng sau nó. Vậy mà đi qua số $1$, bánh xe lăn êm ru.

Cậu nói đúng về các thanh tà vẹt trước số $1$. Chỗ khác nhau nằm ở bên kia. Hãy gom tất cả các phân số nhỏ hơn $1$ thành một đống. Một số mà không số nào trong đống vượt quá thì gọi là một **cận trên** của đống ấy. Ở đây $1$ là một cận trên, $2$ và $\frac32$ cũng thế. Và trong các cận trên có một số **nhỏ nhất**: đó chính là $1$, vì với số nào nhỏ hơn $1$, trong đống cũng có những số lớn hơn số ấy. Đống này không có số lớn nhất, nhưng nó có mép, và ở mép có một thanh tà vẹt.

Bây giờ hãy lấy đống gồm tất cả các phân số $q$ có $q\cdot q$ nhỏ hơn $2$. Đống này có cận trên, chẳng hạn $2$, $\frac32$ và $\frac{17}{12}$. Cận trên không thể nằm bên trái chỗ kêu, vì ở đó luôn còn một số trong đống gần chỗ kêu hơn. Vậy các cận trên là những phân số bên phải chỗ kêu, và trong đó không có số đầu tiên.

| Đống gồm mọi phân số | Có số lớn nhất không? | Có cận trên nhỏ nhất không? | Bánh xe |
|---|---|---|---|
| nhỏ hơn $1$ | không | có, là $1$ | êm |
| không vượt quá $1$ | có, là $1$ | có, là $1$ | êm |
| có bình phương nhỏ hơn $4$ | không | có, là $2$ | êm |
| có bình phương nhỏ hơn $2$ | không | không | kêu |

![Hình 6. Hai đống không có số lớn nhất. Các cận trên của đống thứ nhất bắt đầu từ 1. Các cận trên của đống thứ hai không có chỗ bắt đầu.](figs/06-vi.svg)

Bây giờ ta nói được khe hở là gì. Một đống phân số khác rỗng có cận trên, nhưng không cận trên nào là nhỏ nhất. Giữa hai phân số luôn có phân số thứ ba, vậy mà chỗ của đường chéo vẫn trống.

Với bác thợ mộc thì chẳng sao. Lăn hai lần, Oliver có độ dài cho một thanh giằng, sai không quá bề ngang một ngón tay. Lăn ba lần thì sai không quá một sợi tóc. Còn với ai muốn trao cho đường chéo *một con số*, thì lăn bao nhiêu lần cũng không đủ.

## Con đường đã đi

![Hình 7. Cái gì dựa trên cái gì. Khe hở dựa trên phép lăn, trên Chương 3 và trên các phân số của truyện 11.4.](figs/07-vi.svg)

Chiều tối, bà đốc công đi bộ dọc theo đường ray tới. Bà ngồi lên xe, hai bạn đẩy bà qua chỗ ấy, và bà nghe thấy tiếng kêu. Bà bảo đẩy ngược lại, rồi nghe thêm một lần nữa.

Bà không trách người đặt ray. Mọi thứ được giao, ông đều đã đặt đúng chỗ. Bà rút cây bút chì sau tai trái và viết: *Một đường thẳng, không có khe hở.* Rồi bà nhìn dòng chữ hồi lâu, và gạch đi bốn chữ cuối. Làm sao đặt mua một đường thẳng không có khe hở, khi chẳng ai chỉ được khe hở bắt đầu từ đâu?

## Bí mật toán học

> Một **cận trên** của tập $A$ gồm các số hữu tỉ là một số $b$ sao cho $q\le b$ với mọi $q$ trong $A$. Nếu trong các cận trên có một số nhỏ nhất, số ấy là **cận trên nhỏ nhất** của $A$, còn gọi là **cận trên đúng**.
>
> **Định lý.** Cho $A=\lbrace q\in\mathbb Q : q^2<2\rbrace$. Khi đó
>
> 1. $A$ khác rỗng, và $2$ là một cận trên của $A$,
> 2. $A$ không có phần tử lớn nhất,
> 3. trong các cận trên của $A$ thuộc $\mathbb Q$ không có số nhỏ nhất.
>
> Vậy $A$ không có cận trên nhỏ nhất trong $\mathbb Q$.
>
> **Phép lăn.** Với số hữu tỉ $b>0$, đặt $N(b)=\frac12\left(b+\frac2b\right)$. Khi đó
>
> $N(b)^2-2=\left(\frac{b^2-2}{2b}\right)^2$ và $b-N(b)=\frac{b^2-2}{2b}$.

Cách đọc các ký hiệu: $\lbrace q\in\mathbb Q : q^2<2\rbrace$ là tập tất cả các số hữu tỉ $q$ thỏa mãn $q^2<2$. Các phân số âm có bình phương nhỏ hơn $2$ cũng nằm trong đó, và điều này không làm thay đổi gì, vì $1$ lớn hơn tất cả các số ấy.

Hai công thức trên làm nên chứng minh. Nếu $b$ là một cận trên thì $b\ge1$, vì $1$ thuộc $A$. Theo Chương 3, $b^2\ne2$. Nếu $b^2<2$ thì $\frac2{N(2/b)}$ là một phần tử của $A$ lớn hơn $b$, và $b$ không còn là cận trên. Vậy $b^2>2$. Theo công thức thứ nhất, $N(b)^2>2$, nên $N(b)$ cũng là cận trên, và theo công thức thứ hai, số này nhỏ hơn $b$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chỗ có bình phương $2$ | Đường chéo quay xuống thanh ray | Chỉ ra chỗ thiếu phân số |
| Phép lăn | Điểm chính giữa $b$ và $\frac2b$ | Tới gần thật nhanh, từ cả hai phía |
| Không có số đầu, không có số cuối | Tấm sắt không cắt được | Thấy rằng khe hở không có mép |
| Cận trên | Số mà không ai trong đống vượt quá | Nói về phía bên kia của một đống |
| Cận trên nhỏ nhất | Bến ở số $1$ | Phân biệt cái mép với khe hở |

## Thử nghĩ xem

1. Hãy lăn một lần từ $b=1$. Bạn tới bên trái hay bên phải chỗ kêu?
2. Với bình phương $3$, ta lấy điểm chính giữa $b$ và $\frac3b$. Hãy bắt đầu từ $2$ và lăn hai lần. Bình phương của kết quả cách $3$ bao xa?
3. Ở mép của đống gồm mọi phân số có bình phương nhỏ hơn $\frac94$, bánh xe có kêu không?

::: {.answers}
**Lời giải.** 1. Số đi cặp với $1$ là $2$, và điểm chính giữa là $\frac32$. Đó là bên phải chỗ kêu, vì $\frac94>2$. Xuất phát từ phân số dương nào thì bình phương của điểm chính giữa cũng lớn hơn $2$. 2. Lần lăn đầu cho $\frac12\left(2+\frac32\right)=\frac74$, lần thứ hai cho $\frac12\left(\frac74+\frac{12}7\right)=\frac{97}{56}$. Bình phương của số này là $\frac{9409}{3136}$, còn $3=\frac{9408}{3136}$. Hai số cách nhau $\frac1{3136}$. 3. Không. Cận trên nhỏ nhất là $\frac32$, vì $\frac32\cdot\frac32=\frac94$. Ở đó có một thanh tà vẹt.
:::

## Ghi chú lịch sử

**Một hình vuông trên đất sét.** Trong bộ sưu tập Babylon của Đại học Yale có một tấm đất sét mang số hiệu YBC 7289. Trên đó vẽ một hình vuông với hai đường chéo, bên cạnh là ba con số. Người ghi chép đếm theo hệ sáu mươi. Cạnh hình vuông là 30. Trên đường chéo ghi 1;24,51,10, tức là $1+\frac{24}{60}+\frac{51}{3600}+\frac{10}{216000}$, khoảng 1,41421296. Đường chéo của hình vuông cạnh 1 dài khoảng 1,41421356. Số thứ ba là 42;25,35, gấp 30 lần số vừa nói: đó là độ dài đường chéo của hình vuông này.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pythagoras's theorem in Babylonian mathematics", MacTutor History of Mathematics, Đại học St Andrews.*
