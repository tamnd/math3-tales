---
title: Vùng đất không lỗ thủng
form: 2
quote: "Nhà một phòng, không góc khuất, bếp lò đặt chính giữa. Ở đây tìm nhau lúc nào cũng thấy, chỉ là có khi phải chạy vài vòng."
by: "Người môi giới trước một ngôi nhà tròn"
---

Alice cầm trong tay một mẩu giấy mà chẳng ai nhận là của mình.

Nó nằm dưới gầm chiếc bàn trống. Danh sách của bà Sevlumma không có nó, và một vật không chủ thì không có ngăn kéo nào để cất. Trên mẩu giấy chỉ ghi $y^2\,dx+2xy\,dy$. Bỏ vào cối xay, nó cho $2y\,dy\wedge dx+2y\,dx\wedge dy$, tức là 0. Mọi thứ đã từ cối xay mà ra thì lần thứ hai đều cho 0. Vậy có lẽ mẩu giấy này cũng từ cối mà ra, và ở đâu đó có một độ cao mang đúng những độ dốc ghi trên giấy.

Chỉ có độ dốc trong tay thì tìm độ cao bằng cách nào? Và có phải lúc nào cũng có một độ cao như thế không?

## Từ nhà gỗ đi thẳng ra

Alice muốn biết độ cao ở chỗ $(2;3)$. Cô đặt độ cao ở nhà gỗ, tại $(0;0)$, bằng 0, rồi đi thẳng tới chỗ ấy và cộng những gì mẩu giấy cho dọc đường.

Ở thời điểm $t$, từ 0 đến 1, ta đứng tại $(2t;3t)$. Ở đó mẩu giấy đọc là $9t^2\,dx+12t^2\,dy$. Đường đi theo hướng $(2;3)$, nên mỗi đơn vị thời gian mẩu giấy cho $9t^2\cdot2+12t^2\cdot3=54t^2$. Cộng lại được $\int_0^154t^2\,dt=18$.

Với một chỗ $(x;y)$ bất kỳ, mọi việc cũng vậy. Ta đứng tại $(tx;ty)$, mỗi miếng là $t^2y^2\cdot x+2t^2xy\cdot y=3xy^2\,t^2$, tất cả là

$$h(x;y)=\int_0^13xy^2\,t^2\,dt=xy^2.$$

Tại $(2;3)$ ta lại được 18. Và các độ dốc của $xy^2$ là $y^2$ và $2xy$, đúng như mẩu giấy ghi. Thế là mẩu giấy đã có chủ.

![Hình 1. Vùng đất mà từ một chỗ nhìn thấy toàn bộ. Từ nhà gỗ có đường thẳng ra đến mọi chỗ, và đường ấy không rời khỏi vùng đất.](figs/01-vi.svg)

## Vì sao ở đó luôn làm được

Có phải chỉ là may mắn không? Ta mới đi trên những đường thẳng từ nhà gỗ ra. Còn mẩu giấy thì nói về các bước theo mọi hướng, kể cả những bước đi ngang.

Oliver vẽ hai chỗ sát nhau, $P$ và $Q$, cùng với nhà gỗ $O$. Đó là một tam giác mảnh. Biên của nó đi từ $O$ đến $P$, từ đó bước một bước nhỏ sang $Q$, rồi trở về nhà. Theo câu trên mảnh nhãn, tổng trên biên này là thứ cỗ máy làm ra từ mẩu giấy, cộng ở phía trong, nên bằng 0. Đường ra $P$ cho $h(P)$, còn đường từ $Q$ về nhà cho $-h(Q)$:

$$h(P)+(\text{bước nhỏ từ }P\text{ sang }Q)-h(Q)=0.$$

Vậy với bước nhỏ ấy, mẩu giấy cho $h(Q)-h(P)$, tức là độ cao leo được. Điều đó đúng với mọi bước nhỏ theo mọi hướng. Mẩu giấy ghi đúng các độ dốc của $h$, nghĩa là như vậy. Thử bằng số: từ $(2;3)$ sang $(2{,}1;3)$, mẩu giấy cho $9\cdot0{,}1=0{,}9$, và $2{,}1\cdot9-18=0{,}9$.

![Hình 2. Tam giác mảnh. Vì phía trong cho 0, bước nhỏ là hiệu của hai đường đi ra.](figs/02-vi.svg)

Lý do này cần hai điều. Mẩu giấy phải cho 0 trong cối xay, và cả tam giác phải nằm trong vùng đất. Điều thứ hai chắc chắn đúng nếu có một chỗ nhìn thấy mọi chỗ khác, tức là đường thẳng từ đó đến mọi chỗ không khi nào rời khỏi vùng đất. Vùng đất như thế gọi là **hình sao**. Nó không cần tròn, và muốn có bao nhiêu mũi nhọn, bao nhiêu chỗ lõm cũng được.

::: {.verse}
**Mẩu giấy không tên**

| Ai kia viết mẩu giấy này,
| Không tên, không tuổi, chẳng hay giấy gì.
| Xay ra chẳng được chút chi,
| Thì cầm lấy giấy mà đi ra ngoài.
|
| Từ nhà thẳng một đường dài,
| Vừa đi vừa cộng, cộng hoài không quên.
| Dừng chân nhìn tổng hiện lên,
| Ấy là độ dốc cộng nên độ cao.
:::

## Cầu thang lên gác mái

Trong lúc đó giáo sư Abel mang chăn lên gác mái. Trong nhà gỗ có một cầu thang xoắn dẫn lên đó, quanh một cây cột to, và trên bản vẽ ngôi nhà nó chỉ là một đốm tròn. Có lúc ông gọi xuống, báo mình đang ở đâu. Oliver nhìn bản vẽ, đứng vào đúng chỗ ấy, mà không thấy giáo sư. Ông đứng cao hơn một tầng, đôi dép của ông ở ngay trên đầu Oliver.

Alice biến chuyện này thành một phép tính. Dạng của góc quay quanh cột là người quen cũ, từ sợi dây quấn quanh cột ở Chương 12:

$$d\theta=\frac{-y\,dx+x\,dy}{x^2+y^2}.$$

Trong cối xay nó cho 0 ở mọi chỗ, chỉ trừ ngay tại cây cột, nơi nó không tồn tại. Cô đi một vòng quanh cột và cộng lại sau mỗi phần tư vòng.

| Sau khi đi | chưa bước nào | một phần tư | nửa vòng | ba phần tư | một vòng |
|---|---:|---:|---:|---:|---:|
| Tổng, đã làm tròn | $0$ | $1{,}57$ | $3{,}14$ | $4{,}71$ | $6{,}28$ |

Cuối cùng cô đứng đúng chỗ đã bắt đầu. Một độ cao phải có một con số ở đó, mà cô lại có hai số, 0 và $2\pi$. Vậy với dạng này, trên vùng đất quanh cột không có độ cao nào. Đi hết một đường khép kín, một độ cao cho tổng 0, còn ở đây tổng là $2\pi$. Vậy cái tên $d\theta$ hứa hơi quá: trên cả vùng đất quanh cột không có độ cao $\theta$ nào để bỏ vào cối mà xay ra nó.

![Hình 3. Bên trái là cầu thang, bên phải là bản vẽ của nó. Trên cầu thang mỗi chỗ có một độ cao. Trên bản vẽ một chỗ có nhiều độ cao.](figs/03-vi.svg)

Lời chứng minh hỏng ở đâu? Dù chọn chỗ nào, cũng không ai nhìn thấy cả vùng đất, vì cây cột che mất phần ở sau nó. Và một tam giác có cây cột ở trong thì không phải chỗ nào cũng là đất. Một sợi dây vòng quanh cột không thể kéo thắt lại thành một điểm mà không ra khỏi vùng đất. Ở đây ta gọi chỗ như thế là một **lỗ thủng**.

Nếu dựng một hàng rào từ cây cột thẳng về phía tây, đến tận cùng vùng đất, thì mọi việc lại ổn. Giờ chỗ $(1;0)$ ở phía đông cây cột nhìn thấy mọi chỗ khác, không ai đi vòng quanh được nữa, và góc trở thành một độ cao thật sự, từ $-\pi$ ở bên này hàng rào đến $\pi$ ở bên kia. Vậy ở quanh từng chỗ một thì phép tính vẫn đúng. Chỉ khi xét cả vùng đất thì mới hỏng, vì ở đó đi vòng quanh cột được.

![Hình 4. Có hàng rào từ cây cột về phía tây, góc lại là một độ cao. Ở hai bên hàng rào, nó chênh nhau 2π.](figs/04-vi.svg)

## Một cái lỗ trong không gian

"Thế nếu cháu khoét một lỗ trong không gian thì sao ạ?" Oliver hỏi. "Nhỏ bằng quả bóng thôi."

Đi vòng quanh một quả bóng cũng được. Khi ấy không gian thiếu một quả bóng, như bản vẽ thiếu chỗ của cây cột. Nhưng sợi dây buộc quanh quả bóng có thể đẩy tuột qua đỉnh, rồi kéo thắt lại. Trong không gian bớt đi một quả bóng, mọi dạng chờ một bước mà cho 0 trong cối xay vẫn có một độ cao. Điều này ở đây ta tạm tin.

Nhưng cả một mặt cầu quanh quả bóng bị lấy đi thì không thể kéo thắt lại thành một điểm, vì vướng chỗ thiếu ấy. Đây là một loại lỗ khác. Nguồn nước của Chương 15, nguồn gửi $4\pi$ qua mọi mặt cầu quanh nó, là một dạng chờ *hai* bước. Ngoài điểm giữa không có nguồn nào, nên cối xay cho 0. Nếu dạng này từ cối mà ra, tổng trên mặt cầu sẽ là một tổng trên biên của mặt cầu. Biên ấy rỗng, và tổng sẽ bằng 0 chứ không phải $4\pi$. Vậy dạng này cũng không từ cối mà ra, và nó tìm ra cái lỗ mà không sợi dây nào tìm ra.

![Hình 5. Sợi dây quanh quả bóng bị lấy đi thì tuột qua đỉnh được. Mặt cầu quanh nó thì ở nguyên tại chỗ.](figs/05-vi.svg)

| Vùng đất | Phép thử | Tổng | Nó tìm thấy gì |
|---|---|---:|---|
| hình sao | mọi đường khép kín, mọi mặt cầu | $0$ | không thấy gì |
| mặt phẳng thiếu một điểm | một vòng quanh điểm ấy | $2\pi$ | cái lỗ chặn sợi dây |
| không gian thiếu một điểm | một mặt cầu quanh điểm ấy | $4\pi$ | cái lỗ chặn mặt cầu |

Trong vùng đất hình sao thì không tìm thấy gì, dù dạng chờ bao nhiêu bước. Ở đó, mọi dạng cho 0 trong cối xay đều do cối xay làm ra. Đó là **bổ đề Poincaré**. Với một bước, ta vừa thấy lý do. Với nhiều bước hơn, ta cũng từ một chỗ đi thẳng ra và vừa đi vừa cộng, nhưng phép tính có nhiều chữ hơn và phải lo nhiều về dấu. Phần ấy ta tạm tin.

Vậy các dạng đóng tìm được lỗ. Ta lấy mọi dạng đóng trên vùng đất, và coi hai dạng là như nhau nếu hiệu của chúng từ cối xay mà ra. Trên vùng đất quanh cột, mọi dạng đóng chờ một bước khi ấy đều như một số nhân với $d\theta$. Điều này ta cũng tạm tin. Vậy còn lại một con số, và vùng đất có một lỗ. Nếu có hai cây cột thì sẽ còn hai con số. Cách đếm ấy trên vùng đất bất kỳ thuộc về tập G4 về đa tạp.

![Hình 6. Lại bức tranh của Truyện 16.4. Vành ở giữa không còn trống nữa. Trên vùng đất hình sao, nó biến mất.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ một mẩu giấy không chủ đến việc đếm những cái lỗ.](figs/07-vi.svg)

Bà Sevlumma ghi $d(xy^2)$ lên mẩu giấy và cất nó vào ngăn kéo của các độ cao. Thế là danh sách của bà không còn gì nữa.

Mọi người ngồi xuống bên chiếc bàn trống. Hai câu hỏi đã đưa họ lên đây. *Khi được đi theo mọi hướng, một vật thay đổi thế nào kể từ chỗ này?* Có thể trả lời bằng một bảng các độ dốc, bảng ấy cho biết mỗi bước nhỏ dẫn đến điều gì. Và *khi cộng mọi thay đổi nhỏ lại, chúng cho ta cái gì?* Chúng cho cái mà ta thấy ở biên. Ở giữa hai câu hỏi ấy là mười lăm chương, và đêm nay chương nào cũng có một món đồ từng nằm trên chiếc bàn này.

::: {.verse}
**Chiếc bàn đã trống**

| Chuông đồng, phấn trắng cất xong,
| Bát tròn nằm ngửa ở trong tủ tường.
| Núi kia vẫn đứng trong sương,
| Chẳng ngăn kéo nhỏ nào nhường chỗ cho.
|
| Hỏi từng hướng một, lần dò
| Từ đây bước nữa, còn do hướng nào.
| Rồi đem bước nhỏ cộng vào,
| Tổng nằm ngay ở hàng rào ngoài biên.
|
| Trong vùng gió xoáy liên miên,
| Đi men theo mép một phen là tường.
| Nhưng nơi có lỗ giữa đường,
| Phải tìm cách khác mà lường phía trong.
:::

Ngoài trời đang sáng dần. Đêm vừa rồi đủ dài cho cả một chương, và đến trưa mới có người phải đi. Biết làm gì với một chiếc bàn mà lần đầu tiên trong năm nay có chỗ trống?

## Bí mật toán học

> **Hình sao:** một tập mở $U\subseteq\mathbb R^n$ là hình sao nếu có một điểm $\mathbf c$ trong $U$ sao cho đoạn thẳng từ $\mathbf c$ đến mọi điểm của $U$ đều nằm trong $U$.
>
> **Bổ đề Poincaré:** cho $U$ là hình sao, $k\ge1$, và $\omega$ là một $k$-dạng trơn trên $U$ với $d\omega=0$. Khi đó có một $(k-1)$-dạng trơn $\eta$ trên $U$ với $d\eta=\omega$.
>
> **Với một bước,** khi $\mathbf c=\mathbf 0$ và $\omega=\sum_i a_i\,dx_i$: $\displaystyle h(\mathbf x)=\int_0^1\sum_i a_i(t\mathbf x)\,x_i\,dt$ cho $dh=\omega$.
>
> **Góc quay:** trên mặt phẳng bỏ gốc tọa độ, $d\theta=\dfrac{-y\,dx+x\,dy}{x^2+y^2}$ là dạng đóng mà không khớp, vì $\displaystyle\oint d\theta=2\pi$ khi đi một vòng.

Độ cao $h$ như vậy còn gọi là **hàm thế** của $\omega$, như ở Chương 12. Đóng nghĩa là $d\omega=0$, còn khớp nghĩa là $\omega=d\eta$ với một $\eta$ nào đó, như ở Truyện 16.4. Mọi dạng khớp đều đóng. Bổ đề nói điều ngược lại, nhưng chỉ cho những vùng đất kiểu này. Ký hiệu $\oint$ là tổng trên một đường khép kín. Một vùng đất không phải hình sao thì chưa chắc đã có lỗ: hai chỗ lõm ở hai bên một góc khuất cũng không nhìn thấy nhau. Khi ấy bổ đề không nói gì, và phải tìm hiểu bằng cách khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đi thẳng ra | Từ nhà gỗ đến chỗ cần biết, vừa đi vừa cộng | Tìm độ cao từ các độ dốc |
| Tam giác mảnh | Hai đường đi ra và một bước nhỏ | Biết vì sao độ cao ấy đúng |
| Hình sao | Một chỗ nhìn thấy mọi chỗ khác | Biết khi nào được dùng bổ đề |
| $d\theta$ | Cầu thang xoắn trên bản vẽ phẳng | Một dạng đóng không có độ cao |
| Hàng rào | Nhát cắt từ cây cột về phía tây | Bớt đất để lấy lại độ cao |
| Đóng mà không khớp | Sợi dây quanh cột, mặt cầu quanh quả bóng | Tìm những cái lỗ |

## Thử nghĩ xem

1. Hãy tìm một độ cao cho $(2x+y)\,dx+x\,dy$ bằng cách đi thẳng ra từ $(0;0)$.
2. Vùng đất hình chữ L có phải là hình sao không? Còn vùng đất hình chữ U?
3. Alice đi quanh cột hai vòng rồi đi ngược lại một vòng. Với $d\theta$ cô được tổng bao nhiêu? Và trên một vòng không bao quanh cây cột thì sao?

::: {.answers}
**Lời giải.** 1. Trong cối xay nó cho $dy\wedge dx+dx\wedge dy=0$. Tại $(tx;ty)$ các miếng là $(2tx+ty)x+tx\cdot y=t(2x^2+2xy)$, và $\int_0^1t\,dt=\frac12$, nên $h=x^2+xy$. 2. Chữ L thì phải, vì từ góc, nơi hai thanh gặp nhau, ta nhìn thấy cả hai thanh. Chữ U thì không, vì không có chỗ nào nhìn được đến tận cuối của cả hai thanh đứng, nếu chúng dài. Dù vậy nó không có lỗ. 3. $4\pi-2\pi=2\pi$. Trên một vòng không bao quanh cây cột thì được 0.
:::

## Ghi chú lịch sử

**Người leo núi.** Năm 1931 Georges de Rham bảo vệ luận án ở Paris. Chủ tịch hội đồng là Élie Cartan, người đã viết ra cỗ máy $d$ năm 1899. Luận án chứng minh điều Cartan từng nêu: một dạng đóng cho 0 trên mọi vật khép kín thì khớp, còn có thêm bao nhiêu dạng khác là do các lỗ quyết định. De Rham cũng là một nhà leo núi, thời sinh viên ông dành những mùa hè cho các chuyến leo khó bậc nhất. Bổ đề mang tên Poincaré, nhưng Hans Samelson tìm thấy chứng minh của nó sớm hơn, trong các bài của Volterra năm 1889.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Georges de Rham", MacTutor History of Mathematics; H. Samelson, "Differential Forms, the Early Days; or the Stories of Deahna's Theorem and of Volterra's Theorem", The American Mathematical Monthly 108 (2001), trang 522 đến 530.*
