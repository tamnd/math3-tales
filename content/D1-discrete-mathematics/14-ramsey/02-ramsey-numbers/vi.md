---
title: Mười tám vị khách
form: 2
quote: "Đô đốc là người làm đầy được cả hai căn phòng mà chẳng ngồi ở phòng nào."
by: "Oliver, đứng sau giá treo áo"
---

Tờ đơn đặt hàng của bác thợ mộc chỉ có đúng một dòng: "Số ghế cần đóng".

Hôm ấy là thứ Năm tuần thứ hai, và bà chủ nhà đã ngồi nhìn dòng ấy từ lúc ăn sáng. Bà định mở một bữa tối lớn. Ba người cùng một kiểu thì bà không sợ nữa, vì cứ sáu vị khách là thế nào cũng có ba người như vậy. Nhưng bốn người thì bà vẫn sợ: bốn người quen nhau cả bốn, hoặc bốn người hoàn toàn xa lạ với nhau. Bà muốn càng nhiều ghế càng tốt, có điều không thừa một chiếc nào so với số khách mời được mà không gặp nạn ấy. Sổ địa chỉ của bà dày đến mức cần sơ đồ nào cũng tìm ra khách. Thế là bà đem câu hỏi ấy giao cho Alice và Oliver. Bữa tiệc nhỏ nhất mà nhóm bốn cùng một kiểu không còn tránh được nữa có bao nhiêu người?

"Gấp đôi trường hợp ba người," Oliver nói. "Tức là mười hai." Cậu đoán thế thôi, mà bác thợ mộc thì không nhận lại ghế.

## Đặt tên cho con số

Trước khi đi tìm một con số, ta hãy đặt tên đã. Giả sử ta sợ $s$ người quen nhau cả, hoặc $t$ người lạ nhau cả. **Số Ramsey** $R(s,t)$ là số khách nhỏ nhất mà với bất kỳ sơ đồ nào, một trong hai điều ấy cũng chắc chắn xảy ra. Chữ $s$ dành cho nhóm đỏ, chữ $t$ dành cho nhóm xanh. Ở truyện trước ta đã tìm được $R(3,3)=6$, còn hôm nay ta cần $R(4,4)$.

Muốn biết chắc một con số như thế phải chứng minh hai nửa, và mỗi nửa cần một cách riêng. "Sáu người là đủ" nói về mọi sơ đồ, nên phải có một lý lẽ. "Năm người chưa đủ" thì chỉ cần một sơ đồ tốt, như cái vòng và ngôi sao. Và khi một bữa tiệc đã đủ lớn, mọi bữa tiệc lớn hơn cũng đủ lớn, vì bên trong đã có bữa tiệc nhỏ kia.

Có những số rất dễ. Với $R(2,4)$, ta sợ hai người quen nhau, hoặc bốn người lạ. Mời bốn vị khách. Hoặc trong đó có hai người quen nhau, hoặc chẳng ai quen ai, và khi ấy cả bốn đều là người lạ. Như thế bốn người là đủ. Còn ba người thì chưa, vì có thể cả ba lạ nhau. Cũng như thế, $R(2,t)=t$. Còn nếu đổi hai màu cho nhau thì chỉ có tên gọi thay đổi, nên $R(3,4)=R(4,3)$.

## Hai căn phòng

Ở truyện trước ta đã nhìn vào một vị khách. Lần này cũng vậy, nhưng ta bắt ông ấy làm việc. Ông đô đốc đứng ở khung cửa giữa hai căn phòng. Ai quen ông, ông mời vào phòng đỏ. Ai lạ với ông, ông mời vào phòng xanh.

![Hình 1. Ông đô đốc chia đôi bữa tiệc. Ông đã xếp tám vị khách, 3 người và 5 người, mà chưa phòng nào đủ đông. Vị khách thứ chín sẽ làm một phòng đủ đông.](figs/01-vi.svg)

Ta thử với một nỗi sợ nhỏ hơn trước đã: ba người quen nhau, hoặc bốn người lạ. Đó là $R(3,4)$.

Trong phòng đỏ, chỉ cần hai người quen nhau là có chuyện, vì cả hai đều quen ông đô đốc, thêm ông vào là ba. Do đó phòng đỏ chỉ cần một cặp quen nhau hoặc bốn người lạ, và bốn vị khách là đủ, vì $R(2,4)=4$. Trong phòng xanh, chỉ cần ba người lạ nhau, vì ông đô đốc cũng lạ với cả ba, thêm ông vào là bốn. Do đó phòng xanh chỉ cần ba người cùng một kiểu, và sáu vị khách là đủ, vì $R(3,3)=6$.

Bây giờ mời $4+6=10$ người. Ông đô đốc chia chín người còn lại. Nếu phòng đỏ có nhiều nhất 3 người và phòng xanh có nhiều nhất 5 người thì ông mới chia được 8 người. Thế nên phòng đỏ có ít nhất 4 người, hoặc phòng xanh có ít nhất 6 người. Đằng nào cũng có chuyện, và $R(3,4)\le10$.

Với mọi $s$ và $t$, ta nói y như vậy. Phòng đỏ cần bớt đi một người quen, phòng xanh cần bớt đi một người lạ:

$$R(s,t)\le R(s-1,t)+R(s,t-1)$$

Công thức này còn cho thấy với nỗi sợ nào cũng có một bữa tiệc đủ lớn. Số nào cũng không vượt quá tổng của hai số đứng trước, mà những số đầu tiên là $R(2,t)=t$ và $R(s,2)=s$. Vì thế tất cả các số ấy đều tồn tại.

## Một cái bảng tự điền

Có quy tắc ấy rồi, ta lập được một bảng mà mỗi ô là tổng của ô ngay trên và ô ngay bên trái.

| | 2 người lạ | 3 người lạ | 4 người lạ | 5 người lạ |
|---|---:|---:|---:|---:|
| **2 người quen** | 2 | 3 | 4 | 5 |
| **3 người quen** | 3 | 6 | 10 | 15 |
| **4 người quen** | 4 | 10 | 20 | 35 |
| **5 người quen** | 5 | 15 | 35 | 70 |

Nghiêng đầu sang một bên, bạn sẽ thấy tam giác Pascal của Chương 3. Chẳng phải tình cờ, vì tam giác Pascal lớn lên theo đúng quy tắc này.

![Hình 2. Mỗi ô là tổng của ô ngay trên và ô ngay bên trái. Bảng cho biết bao nhiêu khách thì chắc chắn là đủ.](figs/02-vi.svg)

Với nhóm bốn người, bảng ghi 20. Hai mươi khách là đủ, và chẳng thể đặt bác thợ mộc quá mười chín chiếc ghế. Nhưng "nhiều nhất là 20" không phải là "bằng 20". Ông đô đốc đã tính rộng tay, vì lúc nào ông cũng lo cả hai phòng cùng rơi vào cảnh xấu nhất. Chuyện ấy có xảy ra được không?

## Chín vị khách và nửa nét đỏ

Ta nhìn lại số 10 trong bảng. Có khi nào chín người đã đủ để có ba người quen nhau hoặc bốn người lạ? Giả sử ai đó có một sơ đồ cho chín người tránh được cả hai. Mỗi người có 8 nét. Ai có bốn nét đỏ thì phòng đỏ của người ấy có bốn người, ai có sáu nét xanh thì phòng xanh có sáu người, và ta đã biết khi ấy có chuyện gì. Thế nên mỗi người có nhiều nhất 3 nét đỏ và nhiều nhất 5 nét xanh, mà tổng là 8, nên phải có đúng 3 và đúng 5.

Bây giờ cả chín người cùng khai số nét đỏ của mình: $9\cdot3=27$ đầu nét. Nhưng nét nào cũng có hai đầu, nên số đầu nét phải là số chẵn. Trong sơ đồ ấy phải có mười ba nét rưỡi màu đỏ! Không thể có sơ đồ nào như thế, và $R(3,4)\le9$.

![Hình 3. Bên trái: mỗi người trong chín người cần ba nét đỏ, mà 27 đầu nét thì không ghép thành cặp được. Bên phải: một sơ đồ cho tám người. Hai người ngồi cạnh nhau hoặc đối diện nhau thì quen nhau.](figs/03-vi.svg)

Tám người thì chưa đủ, như nửa bên phải của Hình 3 cho thấy. Trong sơ đồ ấy, hai người quen nhau ngồi cách nhau 1 hoặc 4 ghế. Người quen của ghế 0 ngồi ở ghế 1, 4 và 7, mà ba ghế này cách nhau 2 hoặc 3 ghế, nên ba người ấy lạ nhau. Ghế nào cũng thế, nên không có ba người quen nhau.

Hai người lạ ngồi cách nhau 2 hoặc 3 ghế. Bốn người lạ thì để lại bốn khoảng quanh bàn, mỗi khoảng ít nhất 2 ghế, mà cả bốn khoảng cộng lại là 8. Vì thế khoảng nào cũng đúng bằng 2, như các ghế 0, 2, 4 và 6. Nhưng ghế 0 và ghế 4 đối diện nhau, nên hai người ấy quen nhau. Thế là cũng không có bốn người lạ, và $R(3,4)$ bằng 9.

Con số 10 đã giảm đi một, và ở bài toán nhóm bốn, ta được lợi những hai lần:

$$R(4,4)\le R(3,4)+R(4,3)=9+9=18$$

## Mười bảy chiếc ghế

Mười tám người là đủ. Nhưng biết đâu mười bảy người đã đủ, hoặc mười hai như Oliver đoán? Muốn trả lời, ta cần nửa còn lại: một sơ đồ.

Mười bảy chiếc ghế xếp quanh bàn, đánh số từ 0 đến 16. Hai người quen nhau nếu ghế của họ cách nhau $1$, $2$, $4$ hoặc $8$ chỗ, tính theo phía gần hơn. Mọi cặp khác là người lạ.

![Hình 4. Sơ đồ cho mười bảy người. Bên trái là các nét đỏ của ghế 0, bên phải là tất cả các nét đỏ. Cặp nào không có nét nối là người lạ.](figs/04-vi.svg)

Có phải thử hết mọi nhóm bốn người không? Có tới 2380 nhóm. Nhưng nhìn từ ghế nào thì cái bàn này cũng như nhau. Nếu ở đâu đó có bốn người quen nhau, ta cứ xoay bàn cho đến khi một người trong nhóm ngồi vào ghế 0. Vì thế chỉ cần xét những người quen của ghế 0. Họ ngồi ở ghế $1$, $2$, $4$, $8$, $9$, $13$, $15$ và $16$. Trong tám người này, có ba người nào quen nhau không?

![Hình 5. Những người quen của ghế 0, xếp theo số ghế, và ai trong họ quen ai. Chẳng hạn ghế 4 và ghế 13 cách nhau 8 chỗ, tính theo phía gần hơn.](figs/05-vi.svg)

Trong Hình 5, mỗi chấm có nét nối sang hai chấm bên cạnh, và một nét bắc ngang. Muốn có bộ ba thì phải có ba nét khép kín. Đi hai nét dọc theo vòng thì tới chấm thứ hai kể từ chỗ xuất phát, mà không nét bắc ngang nào ngắn như vậy. Cũng không chấm nào có tới hai nét bắc ngang. Thế nên ở đây không có bộ ba nào, và cả bàn không có bốn người nào quen nhau cả bốn.

Còn bốn người lạ thì sao? Có một mẹo: mời mọi người đổi chỗ. Người ở ghế 1 sang ghế 3, người ở ghế 2 sang ghế 6, cứ thế mà đổi. Ghế $x$ sang ghế $3x$, quá 16 thì đếm tiếp từ 0, nên ghế 6 sang 18, tức là ghế 1. Trước khi đổi mà hơn nhau một ghế thì đổi xong hơn nhau ba ghế. Vì thế khoảng cách nào cũng dài gấp ba.

| Khoảng cách lúc đầu | 1 | 2 | 4 | 8 | 3 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dài gấp ba | 3 | 6 | 12 | 24 | 9 | 15 | 18 | 21 |
| Tính theo phía gần hơn | 3 | 6 | 5 | 7 | 8 | 2 | 1 | 4 |

Không khoảng cách nào thành 0, nên không có hai người nào vào chung một ghế. Bốn khoảng cách của người quen biến thành bốn khoảng cách của người lạ, và ngược lại. Nếu có bốn người lạ thì đổi chỗ xong, họ ngồi như bốn người quen nhau, mà bàn này không có bốn người như thế.

Cả hai nửa đã xong, và con số đã rõ:

$$R(4,4)=18$$

Ông đô đốc đứng ở khung cửa từ nãy đến giờ, nghe vậy thì đắc ý lắm:

::: {.verse}
**Ông đô đốc đứng cửa**

| Ông đứng ngay khung cửa,
| Chia khách ra hai bên:
| "Phòng đỏ, ai từng gặp,
| Phòng xanh, ai chưa quen."
|
| Nếu trong phòng đỏ ấy
| Có ba người quen nhau,
| Ông vào là đủ bốn,
| Chẳng cần tìm thêm đâu.
|
| Phòng xanh, ba người nọ
| Mà chẳng ai quen ai,
| Ông cũng lạ với họ:
| Bốn, kể người đứng ngoài.
|
| "Lỡ chẳng phòng nào đủ?"
| "Thì mời thêm khách vào.
| Kể cả tôi, mười tám,
| Nhóm bốn trốn đằng nào!"
:::

Bà chủ nhà ghi số "17" vào tờ đơn, rồi ghi thêm "có đệm".

## Còn nhóm năm người?

"Thế thì với năm người," Oliver nói, "chắc cũng ra một số nào đó, chỉ mất công thêm một chút." Giáo sư Abel đang đi tìm chiếc găng tay còn lại. Ông bảo người ta đã bỏ chút công ấy suốt cả một đời người, mà đến nay vẫn chưa ai biết con số.

| Nhóm cùng một kiểu | Số khách nhỏ nhất |
|---|---|
| 3 người | 6 |
| 4 người | 18 |
| 5 người | từ 43 đến 46 (theo bản tổng kết năm 2026) |
| 6 người | từ 102 đến 160 (theo bản tổng kết năm 2026) |

Đã có một sơ đồ cho 42 người mà không có nhóm năm nào cùng một kiểu, và đã có chứng minh rằng 46 người là đủ. Hai điều này ta tạm tin, còn lý lẽ nằm ở đâu thì ghi chú lịch sử sẽ nói. Sao không giao những sơ đồ ở giữa cho máy tính? Với 43 người có 903 nét, tức là $2^{903}$ sơ đồ, một số có 272 chữ số. Một cỗ máy mỗi giây xem được một tỉ sơ đồ thì sau một tỉ năm mới xem được một số sơ đồ có 26 chữ số. Chương trình khéo thì mỗi lần gạt đi được cả loạt sơ đồ, nhưng với nhóm năm người, đến nay như thế vẫn chưa đủ.

## Con đường đã đi

![Hình 6. Hai nửa làm nên một con số.](figs/06-vi.svg)

Mười bảy chiếc ghế được giao đến, có đệm đàng hoàng. Nhưng một lá thư của họ hàng cũng đến theo. Thứ Năm tới, cả họ muốn đến ăn tối, và bà chủ nhà tái mặt. Anh em họ không phải là bạn mình chọn, mà cũng chẳng phải người lạ. Cây bút hai màu của bà không có nét nào dành cho họ. Khi có ba màu, liệu có còn một con số đủ lớn hay không? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> **Định nghĩa.** **Số Ramsey** $R(s,t)$ là số $n$ nhỏ nhất sao cho với mọi cách tô màu các cạnh của $K_n$ bằng hai màu đỏ và xanh, luôn có $s$ đỉnh mà mọi cạnh nối chúng đều đỏ, hoặc $t$ đỉnh mà mọi cạnh nối chúng đều xanh.
>
> **Trường hợp nhỏ.** $R(2,t)=t$ và $R(s,t)=R(t,s)$.
>
> **Định lý.** Với $s,t\ge3$, các số này đều tồn tại, và
> $$\begin{gathered}R(s,t)\le R(s-1,t)+R(s,t-1),\\ R(s,t)\le\binom{s+t-2}{s-1}.\end{gathered}$$
>
> **Chứng minh.** Lấy số đỉnh bằng vế phải của dòng thứ nhất, và gọi $v$ là một trong các đỉnh ấy. Các đỉnh còn lại chia thành tập đỏ và tập xanh, theo màu của cạnh nối với $v$. Nếu tập đỏ có ít hơn $R(s-1,t)$ đỉnh và tập xanh có ít hơn $R(s,t-1)$ đỉnh thì tổng số đỉnh không đủ. Do đó có một tập đủ lớn, và thêm $v$ vào là đủ nhóm. Dòng thứ hai đúng khi $s=2$ hoặc $t=2$, vì khi ấy hai vế đều bằng $t$ hoặc bằng $s$. Mỗi số tổ hợp khác là tổng của hai số đứng trước, theo quy tắc của tam giác Pascal, nên dòng thứ hai suy ra từ dòng thứ nhất.
>
> **Các giá trị đã biết.** $R(3,3)=6$, $R(3,4)=9$, $R(4,4)=18$.

Cách đọc các ký hiệu: $\binom{s+t-2}{s-1}$ là số tổ hợp chập $s-1$ của $s+t-2$, tức là số cách chọn $s-1$ vật trong $s+t-2$ vật. Với $s=t=4$, đó là $\binom63=20$. Muốn chứng minh $R(s,t)\le n$, ta phải nói về mọi cách tô màu $K_n$. Muốn chứng minh $R(s,t)>n$, chỉ cần một cách tô màu $K_n$ không có cả hai nhóm.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số Ramsey | Con số trên tờ đơn đặt ghế | Hỏi xem bao nhiêu thì đủ lớn |
| Hai nửa | Một lý lẽ cho mọi sơ đồ, một sơ đồ cho phía kia | Biết khi nào một con số đã chứng minh xong |
| Chia khách theo một người | Ông đô đốc đứng ở khung cửa | Biến một câu hỏi lớn thành hai câu nhỏ hơn |
| Bảng cộng dồn | Tam giác Pascal nằm nghiêng | Tìm một con số chắc chắn là đủ |
| Đếm đầu nét | Mười ba nét rưỡi màu đỏ | Bớt được một ở con số chắc chắn đủ |
| Sơ đồ xếp vòng tròn | Mười bảy chiếc ghế nhìn từ đâu cũng như nhau | Chứng tỏ bữa tiệc nhỏ hơn thì chưa đủ |

## Thử nghĩ xem

1. Điền thêm một ô vào bảng: bao nhiêu khách thì chắc chắn đủ để có ba người quen nhau hoặc sáu người lạ? Con số thật là 18. Như vậy có mâu thuẫn với ô của bạn không?
2. Người ta biết rằng $R(4,5)=25$. Quy tắc hai căn phòng cho biết gì về $R(5,5)$?
3. Oliver vẽ lại sơ đồ tám người, nhưng lần này chỉ hai người ngồi cạnh nhau mới quen nhau. Hỏng ở chỗ nào?

::: {.answers}
**Lời giải.** 1. Ô ngay trên thuộc hàng "2 người quen" và bằng 6, ô bên trái bằng 15. Tổng là 21. Không có gì mâu thuẫn, vì bảng chỉ nói "nhiều nhất là 21". 2. $R(5,5)\le25+25=50$. Con số 46 trong bản tổng kết tốt hơn, và phải tốn nhiều công hơn hẳn. 3. Bỏ các cặp đối diện đi thì khách ở ghế 0, 2, 4 và 6 không ai quen ai: đó là bốn người lạ.
:::

## Ghi chú lịch sử

**Nếu khách từ vũ trụ hỏi.** Nhà toán học Hungary Paul Erdős thích kể một câu chuyện để nói những số này khó đến đâu. Có kẻ từ hành tinh khác đến, dọa một năm nữa sẽ phá hủy trái đất, trừ khi ta nói được con số cho nhóm năm người. Khi ấy, ông bảo, ta nên huy động mọi bộ óc giỏi nhất và mọi máy tính nhanh nhất, và có lẽ sẽ tìm ra. Nhưng nếu họ hỏi con số cho nhóm sáu người thì chỉ còn cách ra tay trước. Năm 2024, Vigleik Angeltveit và Brendan McKay hạ cận trên cho nhóm năm người xuống 46, bằng một phép tính lớn trên máy tính. Hai ông viết hai chương trình riêng để đối chiếu. Trong bản tổng kết tháng 4 năm 2026, con số cho nhóm năm người vẫn chưa ai biết, chỉ biết nằm từ 43 đến 46.

*Nguồn: R. L. Graham và J. H. Spencer, "Ramsey Theory", Scientific American, tháng 7 năm 1990; V. Angeltveit và B. D. McKay, "R(5,5) ≤ 46", arXiv:2409.15709, 2024; S. P. Radziszowski, "Small Ramsey Numbers", Electronic Journal of Combinatorics, DS1, bản sửa thứ 18, 24 tháng 4 năm 2026.*
