---
title: Lật nghiêng đống thùng
form: 2
quote: "Bà lái đò gọi tôi là hàng dài nhất. Oliver gọi tôi là chân của năm chồng. Tôi có nhúc nhích gì đâu."
by: "Hàng dưới cùng của một đống thùng"
---

Thùng nào lên bến cũng phải ghi sổ hai lần: một người đứng ghi, một người ngồi ghi. Đó là một luật cũ để chống ngủ gật. Khi sà lan chở thùng đã dỡ xong, bà lái đò đứng trên cầu tàu và ghi: $5+3+3+1$. Oliver ngồi trong chiếc thuyền bên cạnh và ghi: $4+3+3+1+1$. Cả hai tổng đều là $12$, và trên sà lan có đúng mười hai chiếc thùng. Vậy mà hai tờ giấy không khớp nhau. Bà lái đò bảo thế thì phải có hai đống, và có kẻ đã giấu đi một đống.

Mọi người tìm đống thứ hai sau nhà kho, dưới những tấm lưới, và sau cùng là dưới con mèo, lúc ấy đang nằm trên đống thứ nhất. Alice cũng tìm giúp, cho đến khi cô nhận ra Oliver vừa tìm vừa nghiêng đầu sang một bên.

Một đống thùng có thể có hai tờ ghi đều đúng không?

## Hàng và chồng

Các thùng giống hệt nhau. Chúng được xếp thành hàng, sát vào vách nhà kho, hàng dài nhất nằm dưới cùng, và không hàng nào dài hơn hàng ngay bên dưới. Nếu không thì sẽ có thùng treo lơ lửng. Bà lái đò đã đếm những hàng nằm ngang, từ dưới lên: $5$, $3$, $3$ và $1$. Oliver đã đếm những chồng đứng, từ vách trở ra: $4$, $3$, $3$, $1$ và $1$. Cả hai đều đếm mỗi thùng một lần.

![Hình 1. Một đống và hai tờ ghi: bốn hàng của bà lái đò, năm chồng của Oliver. Đường đứt nét đi chéo lên từ góc vách.](figs/01-vi.svg)

Viết một số thành tổng của những số nguyên dương mà không kể thứ tự, đó là lập một **phân hoạch của số nguyên** ấy. Từng số trong tổng gọi là một **phần**. Ở 8.1, ta chia người thành nhóm, và ai đi với ai là điều quan trọng. Ở đây chẳng ai có tên, chỉ còn lại các cỡ. Ba chuyến $12\mid34$, $13\mid24$ và $14\mid23$ đều thành $2+2$. Ta luôn viết phần lớn nhất trước, đúng như cách xếp thùng.

Bây giờ hãy lật nghiêng đống thùng để mỗi chồng thành một hàng. Lật nghiêng ở đây nghĩa là lật cả đống qua đường đứt nét trong hình 1, như lật một lá bài. Chồng sát vách thành hàng dưới cùng, chồng thứ hai thành hàng thứ hai, cứ thế tiếp tục. Chỉ xoay tờ giấy một góc vuông thì không được, vì khi ấy thùng sẽ treo trên vách hoặc dựa sang phía không có vách.

Đống đã lật vẫn xếp đúng luật, vì các chồng cũng thấp dần từ vách trở ra. Phân hoạch mới gọi là phân hoạch **liên hợp** của phân hoạch cũ. Lật thêm một lần nữa thì phân hoạch cũ trở lại. Hai tờ giấy trên bến là hai phân hoạch liên hợp với nhau, và không ai ghi sai.

::: {.verse}
**Đống thùng mất tích**

| Bà ghi trên bến: bốn hàng,
| Cậu ghi năm số, đàng hoàng như ai.
| Mười hai thùng, chẳng đếm sai,
| Phải chăng còn đống thứ hai nơi nào?
| Nâng mèo, giở lưới xôn xao,
| Thì ra một đống, nhìn vào nghiêng nghiêng.
:::

## Vì sao hệ thức của thuyền không dùng được

Sau buổi múa, Oliver đã hỏi có bao nhiêu cách xếp tám chiếc thùng. Ta bắt đầu từ số hàng. Khi đi thuyền, người khách cuối cùng ngồi ghép vào một trong $k$ nhóm hoặc mở một nhóm mới. Oliver muốn làm y như thế với chiếc thùng cuối: đặt nó vào một trong $k$ hàng, hoặc bắt đầu một hàng mới.

Cậu thử với bốn thùng xếp thành hai hàng. Ba thùng thành hai hàng thì có một cách, $2+1$, và ba thùng thành một hàng cũng có một cách. Vậy cậu đoán sẽ có $2\cdot1+1=3$ đống. Nhưng chỉ có hai đống, $3+1$ và $2+2$.

Sai ở đâu? Nếu thùng cuối vào hàng dài của $2+1$, ta được $3+1$. Nếu nó làm một hàng mới trên $3$, ta cũng được $3+1$. Bác thợ đồng hồ thì có thể mời lên bờ, và ta thấy được bác vừa ngồi ở đâu. Một chiếc thùng không tên thì không tìm lại được nữa.

Vì thế ta không hỏi chiếc thùng cuối. Ta hỏi hàng trên cùng. Hoặc nó có một thùng, hoặc nó có nhiều hơn.

**Một thùng.** Hãy nhấc thùng ấy đi. Đống còn lại ít hơn một thùng và ít hơn một hàng, và có thể là bất cứ đống nào như thế.

**Nhiều hơn một thùng.** Khi ấy hàng nào cũng có ít nhất hai thùng, vì hàng trên cùng là hàng ngắn nhất. Hãy lấy của mỗi hàng một thùng, tức là lấy cả chồng sát vách. Số thùng bớt đi $k$, còn số hàng vẫn như cũ.

![Hình 2. Hàng trên cùng có một thùng: nhấc thùng ấy đi. Có nhiều hơn: lấy đi cả chồng sát vách.](figs/02-vi.svg)

Cả hai việc đều làm ngược lại được, và chỉ có một cách: đặt thêm một thùng làm hàng mới, hoặc thêm cho mỗi hàng một thùng. Nếu viết $p_k(n)$, đọc là "p k của n", cho số đống có $n$ thùng và đúng $k$ hàng, ta có

$$p_k(n)=p_{k-1}(n-1)+p_k(n-k).$$

Với tám thùng và ba hàng, đó là $p_2(7)+p_3(5)=3+2=5$. Đây là cả năm đống.

| Đống thùng | Hàng trên cùng | Sau khi lật nghiêng |
|---|---:|---|
| $6+1+1$ | 1 | $3+1+1+1+1+1$ |
| $5+2+1$ | 1 | $3+2+1+1+1$ |
| $4+3+1$ | 1 | $3+2+2+1$ |
| $4+2+2$ | 2 | $3+3+1+1$ |
| $3+3+2$ | 2 | $3+3+2$ |

Muốn bắt đầu lập bảng, ta quy ước như với những chiếc thuyền: không thùng nào, không hàng nào, thì kể là một đống. Từ đó, số nào cũng tính được từ hai số ở phía trên. Ô trống trong bảng nghĩa là số 0, vì ba thùng chẳng thể xếp thành năm hàng. Chẳng hạn $p_5(8)=p_4(7)+p_5(3)=3+0=3$. Cột cuối cùng trả lời câu hỏi của Oliver: có $22$ cách xếp tám chiếc thùng.

| Số thùng | 1 hàng | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Tất cả |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | | | | | | | | 1 |
| 2 | 1 | 1 | | | | | | | 2 |
| 3 | 1 | 1 | 1 | | | | | | 3 |
| 4 | 1 | 2 | 1 | 1 | | | | | 5 |
| 5 | 1 | 2 | 2 | 1 | 1 | | | | 7 |
| 6 | 1 | 3 | 3 | 2 | 1 | 1 | | | 11 |
| 7 | 1 | 3 | 4 | 3 | 2 | 1 | 1 | | 15 |
| 8 | 1 | 4 | 5 | 5 | 3 | 2 | 1 | 1 | 22 |

![Hình 3. Cả 22 đống có tám thùng, xếp theo số hàng.](figs/03-vi.svg)

## Hai câu hỏi, một con số

Hãy trở lại bảng năm đống ở mục trước và nhìn cột bên phải. Đống có ba hàng thì chồng sát vách có ba thùng. Lật nghiêng, chồng ấy thành hàng dưới cùng. Vậy năm đống đã lật chính là những đống có tám thùng mà hàng dài nhất có $3$ thùng. Không sót đống nào, vì một đống như thế lật trở lại thì có ba hàng. Nói chung:

Số phân hoạch của $n$ thành $k$ phần bằng số phân hoạch của $n$ có phần lớn nhất là $k$.

Chẳng cần đếm cũng biết, vì phép lật đã ghép các đống ở bên này với các đống ở bên kia, mỗi đống một bạn.

![Hình 4. Ở trên là năm đống có ba hàng, ở dưới mỗi đống là bạn của nó với hàng dài nhất có 3 thùng. Đống nào cũng được lật qua đường đứt nét.](figs/04-vi.svg)

Ở quầy vé, điều này có ích. Cước chở tám chiếc thùng là $8$ đồng, và có các đồng xu $1$, $2$ và $3$ đồng. Có bao nhiêu cách trả tiền, nếu không kể thứ tự các đồng xu? Ta cần số phân hoạch của $8$ không có phần nào lớn hơn $3$. Lật nghiêng lại, đó là các đống có nhiều nhất ba hàng, và bảng đã có sẵn: $1+4+5=10$.

Có thể kiểm tra bằng cách đếm số xu $3$ đồng. Không có xu nào như thế thì phải trả $8$ đồng bằng xu $1$ và xu $2$, với từ $0$ đến $4$ xu $2$ đồng: $5$ cách. Có một xu thì còn $5$ đồng, với từ $0$ đến $2$ xu $2$ đồng: $3$ cách. Có hai xu thì còn $2$ đồng: $2$ cách. Tất cả là $5+3+2=10$.

## Những đống soi gương

Trong năm đống ấy, đống $3+3+2$ lật nghiêng vẫn như cũ. Với nó, đường đứt nét là một tấm gương: hai bên giống hệt nhau. Phân hoạch như thế gọi là phân hoạch **tự liên hợp**. Trong $22$ đống còn đống nào như thế? Có thể lật thử tất cả, nhưng với hai mươi thùng thì đã có $627$ đống. Tháo một đống như vậy ra thì dễ hơn.

Hàng dưới cùng và chồng sát vách ghép lại thành một cái móc. Chúng dài bằng nhau, và chiếc thùng ở góc thuộc về cả hai, nên cái móc có một số lẻ thùng. Hãy lấy nó đi. Phần còn lại vẫn là một đống lật nghiêng không đổi, và móc của nó nhỏ hơn. Vậy các móc đều có số thùng lẻ và khác nhau.

Ngược lại, số lẻ nào cũng gập đôi ở giữa được thành một cái móc. Móc nhỏ hơn thì hai cánh ngắn hơn, ít nhất là một thùng, nên nó nằm lọt vào góc của móc lớn. Với tám thùng, ta cần những số lẻ khác nhau có tổng bằng $8$. Đó là $7+1$ và $5+3$, ngoài ra không có gì khác. Vậy có đúng hai đống soi gương vẫn như cũ, là $4+2+1+1$ và $3+3+2$.

![Hình 5. Hai đống có tám thùng lật nghiêng vẫn như cũ, và những cái móc của chúng.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ hai tờ ghi đến những cái móc.](figs/06-vi.svg)

Hỏi về số hàng cũng là hỏi về hàng dài nhất, và ta được chọn câu nào dễ trả lời hơn.

::: {.verse}
**Hỏi hàng trên cùng**

| Hàng trên chỉ một chiếc thùng,
| Nhấc ra, hàng ấy cũng cùng mất đi.
| Nhiều hơn, cũng chẳng khó gì,
| Mỗi hàng bớt một, kể chi ít nhiều.
| Số hàng vẫn đúng bấy nhiêu.
| Cộng hai số cũ, có liều gì đâu.
:::

Khi các thùng đã được khiêng đi hết, trên sà lan còn lại một thứ không tờ giấy nào ghi: một chiếc tủ cũ có mười hai ngăn kéo. Bên hông tủ có dòng chữ "Phòng cờ hiệu". Tám ngăn đầy giấy tờ. Bốn ngăn còn lại mang chữ *Trống*, và khi Alice kéo thử, cô chỉ thấy những mẩu giấy ghi câu hỏi. Quy tắc nào phải nằm trong đó, và vì sao chưa ai tìm ra?

## Bí mật toán học

> **Phân hoạch của số nguyên.** Một phân hoạch của $n$ viết $n$ thành tổng của những số nguyên dương. Thứ tự không được tính. Mỗi số hạng gọi là một phần. $p_k(n)$ là số phân hoạch của $n$ có đúng $k$ phần.
>
> **Hệ thức.** $p_0(0)=1$, $p_0(n)=0$ với $n\ge1$, $p_k(n)=0$ với $n<k$, và với $n\ge k\ge1$
> $$p_k(n)=p_{k-1}(n-1)+p_k(n-k).$$
>
> **Lật nghiêng.** Lật nghiêng một đống là lật nó qua đường chéo đi từ góc vách. Phần thứ $j$ của phân hoạch liên hợp là số các phần lớn hơn hoặc bằng $j$. Lật hai lần thì trở lại phân hoạch cũ. Vì thế số phân hoạch của $n$ có đúng $k$ phần bằng số phân hoạch của $n$ có phần lớn nhất là $k$, và số phân hoạch có nhiều nhất $k$ phần bằng số phân hoạch không có phần nào lớn hơn $k$.
>
> **Soi gương.** Phân hoạch liên hợp với chính nó gọi là phân hoạch tự liên hợp. Số phân hoạch tự liên hợp của $n$ bằng số phân hoạch của $n$ thành những phần lẻ khác nhau.

Trong đống $5+3+3+1$, bốn hàng có ít nhất $1$ thùng, ba hàng có ít nhất $2$, ba hàng có ít nhất $3$, một hàng có ít nhất $4$ và một hàng có ít nhất $5$. Đó là $4+3+3+1+1$, tờ ghi của Oliver.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân hoạch của số nguyên | Thùng xếp thành hàng, hàng dài nhất nằm dưới | Đếm khi chỉ có cỡ là quan trọng |
| Hệ thức cho $p_k(n)$ | Lấy một thùng trên cùng, hoặc cả chồng sát vách | Lập bảng |
| Vì sao không theo hệ thức của thuyền | Thùng không tên thì không tìm lại được | Nhận ra cái bị đếm hai lần |
| Liên hợp | Oliver nghiêng đầu sang một bên | Đổi "bao nhiêu phần" lấy "phần lớn cỡ nào" |
| Đồng xu | Nhiều nhất ba hàng cho các xu đến $3$ đồng | Đọc số cách trả tiền từ bảng |
| Cái móc | Một số lẻ gập đôi | Tìm những đống soi gương |

## Thử nghĩ xem

1. Hãy lật nghiêng đống $4+2+1$. Tờ ghi mới của nó là gì?
2. Có bao nhiêu cách xếp chín thùng thành ba hàng? Hãy dùng hệ thức và bảng.
3. Những đống nào có chín thùng lật nghiêng vẫn như cũ? Hãy bắt đầu từ những số lẻ khác nhau.

::: {.answers}
**Lời giải.** 1. Ba hàng có ít nhất một thùng, hai hàng có ít nhất hai, một hàng có ít nhất ba và một hàng có ít nhất bốn: $3+2+1+1$. 2. $p_3(9)=p_2(8)+p_3(6)=4+3=7$. 3. Tổng của những số lẻ khác nhau là $9$ và $5+3+1$. Cách thứ nhất cho một móc, $5+1+1+1+1$. Cách thứ hai cho ba móc lồng vào nhau, $3+3+3$, một hình vuông.
:::

## Ghi chú lịch sử

**Một cú ăn may.** Tháng Giêng năm 1847, John Couch Adams ra một bài toán về những tổng như thế trong một đề thi ở Cambridge. Norman Macleod Ferrers giải nó bằng những hàng chấm mà ông đọc một lần theo hàng, một lần theo cột. Ông không công bố ý tưởng ấy. James Joseph Sylvester làm việc đó thay ông vào năm 1853, có nêu tên người nghĩ ra, và vì thế các hình chấm được gọi là biểu đồ Ferrers. Năm 1883, Ferrers gọi nó là cú ăn may của mình hơn ba mươi năm trước.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Norman Macleod Ferrers", MacTutor History of Mathematics Archive.*

**Hai trăm dòng tính bằng tay.** Percy MacMahon, từng là thiếu tá pháo binh, đã tính bằng tay xem mỗi số cho đến $200$ có bao nhiêu phân hoạch. Bảng của ông được in năm 1918, và nhờ nó G. H. Hardy và Srinivasa Ramanujan kiểm tra được công thức mới của họ. Năm 1919, Ramanujan hỏi ông rằng số ứng với $1000$ là chẵn hay lẻ. MacMahon trả lời rằng ông mất chừng năm phút và thấy nó lẻ. Hardy viết rằng khi tính toán, MacMahon nói chung nhanh và chính xác hơn Ramanujan một chút.

*Nguồn: Paul Garcia, "The life and work of Major Percy Alexander MacMahon", luận án tiến sĩ, The Open University, 2006, arXiv:1607.01321.*
