---
title: Con đò trên bàn bếp
form: 2
quote: "Nghe nói về lâu về dài thì tôi sẽ lặng xuống. Chẳng ai hỏi tôi một câu."
by: "Cái cúc trên áo gi lê của ông Arthur"
---

Áo gi lê của ông Arthur đứt mất một cái cúc. Ông chưa đính lại, vì đồng xu không đồng ý. Chiều Chủ nhật, cái cúc nằm giữa bàn bếp nhà Alice và làm con đò.

Bên cạnh là một cái cốc đựng mười đồng xu, một túi gạo và một chiếc đĩa. Cậu bé Oliver mang tới một cái nắp chai, vì cậu đã chán đồng xu lắm rồi. Đồng xu bảo ông Arthur đến lúc ba giờ và mang theo bánh ngọt. Ông đến đúng ba giờ với nửa cái bánh, vì dọc đường ông đã hỏi lại đồng xu lần nữa.

Mọi điều trong trang này bạn đều làm theo được. Lần nào cũng hãy viết ra điều mình đoán trước khi bắt đầu. Đáp số nằm ở cuối phần câu đố.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: cái cúc và tỉ lệ

Bạn cần mười đồng xu giống nhau, một cái cốc, một cái cúc, bút chì và giấy kẻ ô.

1. Vẽ một hàng ô rồi đánh số từ giữa ra: 1, 2, 3 về bên phải, −1, −2, −3 về bên trái. Mỗi bên bốn mươi ô là đủ. Đó là các bến. Đặt cái cúc vào ô 0.
2. Bên dưới, vẽ một đoạn thẳng từ 0 đến 1. Đoạn này dành cho tỉ lệ ngửa.
3. Lắc cốc rồi đổ xu ra bàn. Đó là **một lượt**, tức là mười lần tung cùng lúc. Mỗi đồng ngửa thì đẩy cái cúc sang phải một ô, mỗi đồng sấp thì đẩy sang trái một ô.
4. Lấy tổng số lần ngửa từ đầu đến giờ chia cho tổng số lần tung, rồi đánh dấu tỉ lệ ấy lên đoạn thẳng. Sau đó lại đổ xu, tất cả hai mươi lượt.

![Hình 1. Mặt bàn sau lượt đầu tiên. Có 7 đồng ngửa và 3 đồng sấp, nên cái cúc ở ô 4 và tỉ lệ là 0,7.](figs/01-vi.svg)

Trước lượt thứ hai, hãy viết ra ba điều bạn đoán. Sau 20 lượt, cái cúc có ở xa ô giữa hơn so với sau 5 lượt không? Khả năng nó dừng đúng ở ô 0 là bao nhiêu? Và tỉ lệ ngửa sẽ cách một phần hai bao xa?

Bây giờ đến cái nắp chai. Khi rơi, nó có thể nằm ngửa hoặc nằm úp, và bạn không biết xác suất nằm ngửa của nó. Bạn sẽ đi tìm con số ấy, đúng theo cách mà cô thư ký phòng quản lý cảng ưa thích. Trước hết hãy viết ra số lần tung, 200. Rồi dùng lời hứa của Hoeffding để tính xem tỉ lệ của bạn sẽ ở gần đến đâu, nếu đếm hai mươi lần thì chỉ được trượt một. Với $n$ lần tung, độ lệch chưa tới

$$d=\sqrt{\frac{\ln40}{2n}},\qquad \ln40\approx3{,}69$$

Sau đó mới tung. (Dùng năm cái nắp giống nhau thì nhanh hơn một cái.) Bạn sẽ ghi gì vào sổ?

### Thí nghiệm thứ hai: kẻ gian lận kiên nhẫn

Ta muốn làm cho một đồng xu cân đối trông như bị lệch. Lấy độ lệch thường gặp của tỉ lệ, bằng $\frac1{2\sqrt n}$ sau $n$ lần tung, rồi vẽ một dải rộng hai độ lệch thường gặp về mỗi phía của một phần hai. Nhiều bản báo cáo dùng một dải kiểu này. Ai định trước 1000 lần tung và chỉ nhìn một lần, sau lần tung cuối, thì đếm hai mươi lần chưa tới một lần gặp tỉ lệ của đồng xu cân đối nằm ngoài dải.

Nhưng bạn thì nhìn sau mỗi lượt. Bạn được dừng lúc nào tùy thích, và bạn có một trăm lượt. *Hãy đưa tỉ lệ ra khỏi dải.* Rồi hãy đoán: trong một trăm người cũng kiên nhẫn như bạn, bao nhiêu người làm được? (Trên màn hình, máy gọi được một trăm người như thế. Trên giấy thì chính bạn là kẻ gian lận.)

::: {.play #patient-cheat}
![Hình 2. Một lần đếm với đồng xu cân đối. Dải hẹp dần sau mỗi lượt. Sau lượt 11 tỉ lệ ở ngoài dải, và kẻ gian lận dừng ngay tại đây.](figs/02-vi.svg)

Trên giấy: dùng cái cốc và cái cúc. Mép dải cách một phần hai đúng $\frac1{\sqrt n}$. Với $n$ lần tung, đó là phần thừa $\sqrt n$ lần ngửa. Cái cúc đứng ở số lần ngửa trừ số lần sấp, tức là gấp đôi phần thừa. Vậy tỉ lệ ở ngoài dải khi cái cúc cách ô 0 hơn $2\sqrt n$ ô. Tức là ít nhất 8 ô sau lượt thứ nhất, 10 ô sau lượt thứ hai, 12 ô sau lượt thứ ba, 14 ô sau lượt thứ tư và 16 ô sau lượt thứ năm. Sau mười lượt là 22 ô và sau hai mươi lượt là 30 ô. Hãy đếm mười lần, mỗi lần nhiều nhất mười lượt. Có bao nhiêu lần bạn có thể dừng lại và bảo rằng đồng xu bị lệch?
:::

### Thí nghiệm thứ ba: gạo thay cho mưa

Bạn cần gạo, một chiếc đĩa tròn, một tờ giấy lớn và bốn quyển sách.

1. Lấy bút chì vẽ theo vành đĩa. Rồi vẽ hình vuông chạm vào đường tròn ở cả bốn cạnh.
2. Dựng sách dọc theo các cạnh hình vuông để gạo không lăn ra ngoài.
3. Từ trên cao thả xuống một thìa gạo, rồi lắc tờ giấy cho tới khi gạo nằm mỏng và đều. Không ai được nhắm.
4. Đếm tất cả các hạt, rồi đếm những hạt trong đường tròn. Hạt nào nằm trên vạch thì tính cho bên chứa phần lớn hơn của nó.

![Hình 3. Hình vuông nằm giữa bốn quyển sách, đường tròn vẽ theo chiếc đĩa và 25 hạt gạo đầu tiên.](figs/03-vi.svg)

Nhân tỉ lệ hạt trong đường tròn với $4$. Bạn chờ đợi con số nào? Với 100 hạt thì con số ấy tốt đến đâu, và với 500 hạt?

Sau đó hãy cố ý làm sai. Đổ gạo vào chính giữa và đừng lắc. Đoán xem con số lệch về phía nào, và nếu dùng nhiều gạo gấp năm thì có đỡ hơn không.

## Câu đố

1. Một nhà trọ cạnh cảng có khách vào đêm $n$ với xác suất $\frac1n$, độc lập với mọi đêm khác. Số khách có tiến tới $0$ theo xác suất không? Có tiến tới $0$ hầu chắc chắn không? (Xác suất để từ đêm $m$ đến đêm $N$ không có ai đến là bao nhiêu?)
2. Tung một đồng xu cân đối 40 lần, được 26 lần ngửa. Tính trung bình thì sau 100 lần tung có bao nhiêu lần ngửa? Phần thừa ra sao, còn tỉ lệ ra sao?
3. Các kiện hàng trên đò độc lập với nhau và có độ lệch thường gặp là 4 kilôgam. Phải cân bao nhiêu kiện để trung bình cộng của chúng có độ lệch thường gặp là 100 gam?
4. Quán trà bốc thăm chọn 800 người trong số khách của mình rồi hỏi họ có thích loại bánh mới không. Tỉ lệ tìm được gần đúng đến đâu, hai mươi lần chỉ được trượt một? Nếu thị trấn đông gấp một trăm lần thì có gì thay đổi?
5. Hai cô thư ký viết về tỉ lệ ngửa. Một cô viết: "Vào tối thứ 10 000, gần như chắc chắn tỉ lệ cách một phần hai chưa tới một phần trăm." Cô kia viết: "Hầu chắc chắn có một buổi tối mà từ đó trở đi tỉ lệ mãi mãi cách một phần hai chưa tới một phần trăm." Đâu là luật yếu, đâu là luật mạnh? Cô thứ hai có nói được buổi tối ấy là khi nào không?
6. Một chiếc lá lớn nằm trên tờ giấy 20 nhân 30 xăngtimét. Trong 500 giọt mưa rơi đều có 210 giọt rơi lên lá. Chiếc lá rộng bao nhiêu, và bạn có thể sai tới bao nhiêu, hai mươi lần chỉ được trượt một?
7. Một đường đi thẳng từ chiều cao 1 tại $x=0$ xuống chiều cao 0 tại $x=\frac12$, rồi đi thẳng lên chiều cao 1 tại $x=1$. Với 2 lần tung, đồng xu vẽ nó thành đường gì? Tại $\frac12$, đường cong cao bao nhiêu với 2 lần tung, và với 4 lần tung?
8. Đúng hay sai? (a) Sau sáu lần sấp liên tiếp thì dễ ra ngửa hơn. (b) Số trường hợp nhiều gấp bốn thì độ lệch thường gặp của trung bình cộng chỉ còn một nửa. (c) Số lần ngửa càng ngày càng gần một nửa số lần tung. (d) Một triệu câu trả lời từ một câu lạc bộ thì tốt hơn một nghìn câu trả lời của những người được bốc thăm.

![Hình 4. Đường gấp khúc của câu đố 7.](figs/04-vi.svg)

::: {.answers}
**Lời giải.**

1. Theo xác suất thì có, vì xác suất có khách là $\frac1n$. Hầu chắc chắn thì không. Xác suất để từ đêm $m$ đến đêm $N$ không có ai đến là $\frac{m-1}m\cdot\frac m{m+1}\cdots\frac{N-1}N=\frac{m-1}N$. Mẫu của phân số trước giản ước với tử của phân số sau, chỉ còn lại tử đầu tiên và mẫu cuối cùng. Số này tiến tới $0$ khi $N$ tăng. Vậy sau bất cứ đêm nào, hầu chắc chắn vẫn còn khách đến nữa.
2. $26+30=56$. Phần thừa là 6 lần ngửa, và tính trung bình thì vẫn là 6. Tỉ lệ đi từ $0{,}65$ xuống $0{,}56$.
3. Độ lệch phải nhỏ đi 40 lần, nên cần $40\cdot40=1600$ kiện.
4. $\sqrt{\frac{\ln40}{1600}}\approx0{,}048$. Không có gì thay đổi. Lời hứa hỏi số trường hợp, không hỏi thị trấn lớn hay nhỏ.
5. Câu thứ nhất là luật yếu, nói về một buổi tối muộn. Câu thứ hai là luật mạnh, nói về mọi buổi tối kể từ một lúc nào đó. Buổi tối ấy đến khi nào thì tùy các lần tung, không ai nói trước được.
6. Tờ giấy rộng 600 xăngtimét vuông, và $600\cdot0{,}42=252$. Dải sai số là $600\cdot\sqrt{\frac{\ln40}{1000}}\approx36$ xăngtimét vuông về mỗi phía.
7. Với 2 lần tung, các chiều cao là $1$, $0$, $1$, và đường cong là $(1-x)^2+x^2$. Tại $\frac12$ nó cao $\frac12$. Với 4 lần tung thì chiều cao ấy là $\frac1{16}(1+4\cdot\frac12+0+4\cdot\frac12+1)=\frac38$. Bản thân đường gấp khúc ở đó cao $0$, và đường cong chậm chạp hạ dần xuống đó.
8. (a) Sai, vì đồng xu không có trí nhớ. (b) Đúng. (c) Sai. Tỉ lệ thì đúng như thế. Còn số lần ngửa thì lệch càng lúc càng xa. (d) Sai. Hỏi thêm ở chỗ sai chỉ làm cho con số sai thêm chính xác.

**Thí nghiệm thứ nhất.** Với đồng xu cân đối, ta tính được chính xác các xác suất. Sau 20 lượt, cái cúc ở xa ô 0 hơn so với sau 5 lượt với xác suất $0{,}68$, và gần hơn với xác suất $0{,}22$. Nó ở đúng ô 0 với xác suất $0{,}056$; sau 5 lượt thì xác suất ấy là $0{,}112$. Sau lượt cuối, độ lệch thường gặp của tỉ lệ là $0{,}035$. Một buổi tối do máy tính tung xu diễn ra như sau:

| Số lượt | Tổng số lần ngửa | Cái cúc | Tỉ lệ |
|---:|---:|---:|---:|
| 1 | 7 | 4 | 0,700 |
| 5 | 25 | 0 | 0,500 |
| 10 | 55 | 10 | 0,550 |
| 15 | 80 | 10 | 0,533 |
| 20 | 105 | 10 | 0,525 |

Ở các lượt 10, 15 và 20, cái cúc đứng ở cùng một ô, vậy mà tỉ lệ vẫn đến gần một phần hai hơn. Mười buổi tối với mười số khởi đầu khác nhau kết thúc ở −30, 0, −10, −4, 34, −24, 0, 6, 10 và 0. Không loại buổi nào.

Với cái nắp chai, khoảng cách là $\sqrt{\frac{\ln40}{400}}\approx0{,}096$. Cái nắp của máy tính nằm ngửa 78 lần trong 200 lần tung. Vậy sẽ ghi vào sổ: từ $0{,}294$ đến $0{,}486$. Máy tính đã được cho biết trước xác suất $0{,}38$. Còn con số của cái nắp nhà bạn thì không ai nói cho bạn được.

**Thí nghiệm thứ hai.** Ai chỉ nhìn một lần, sau lượt cuối, thì thấy đồng xu cân đối nằm ngoài dải với xác suất $0{,}046$. Với kẻ gian lận kiên nhẫn, xác suất là $0{,}16$ trong vòng mười lượt, $0{,}28$ trong năm mươi lượt và $0{,}33$ trong một trăm lượt. Cứ ba người thì một người làm được. Trên giấy, với mười lần đếm, mỗi lần nhiều nhất mười lượt, thường sẽ có một hay hai lần cho bạn dừng. Trong mười người do máy tính gọi đến, bốn người có dịp để dừng, ở các lượt 4, 11, 75 và 3, còn sáu người thì không. Sau lượt cuối, cả mười tỉ lệ đều nằm trong dải.

**Thí nghiệm thứ ba.** Hình tròn chiếm $\frac\pi4\approx0{,}785$ hình vuông, nên con số lặng dần về $\pi$. Với 100 hạt, Hoeffding hứa lệch không quá $0{,}54$ về mỗi phía, với 500 hạt là $0{,}24$. Hạt nằm giữa đống thì chắc chắn ở trong đường tròn, nên gạo đổ vào giữa cho con số quá lớn, và thêm gạo cũng không cứu được:

| Số hạt | Có lắc: trong đường tròn | Tỉ lệ nhân 4 | Đổ vào giữa: trong đường tròn | Tỉ lệ nhân 4 |
|---:|---:|---:|---:|---:|
| 50 | 34 | 2,72 | 46 | 3,68 |
| 100 | 77 | 3,08 | 94 | 3,76 |
| 200 | 151 | 3,02 | 187 | 3,74 |
| 500 | 386 | 3,09 | 469 | 3,75 |
:::

## Sổ tay của cả chương

Trong lúc chờ cơm chín, Alice chép sáu truyện vào một trang giấy.

| Truyện | Câu hỏi | Viết ra điều gì | Rồi sẽ ra sao | Phải để ý |
|---|---|---|---|---|
| Ngọn đèn | Đèn có tắt không? | Một hàng, một cột hay một bảng xác suất | Hầu chắc chắn, theo xác suất, theo phân phối | Chỉ suy ra được từ trước đến sau, không ngược lại |
| Sổ nhật ký | Có phải đến lượt mặt sấp không? | Trung bình cộng của $n$ trường hợp | Ở gần kỳ vọng vào một lúc muộn | Phần thừa bị pha loãng, không được trả lại |
| Bút đỏ | Bao nhiêu là đủ? | $2\,e^{-2nd^2}$ | Chắc thì rẻ, gần thì đắt | Định trước $n$ rồi mới bắt đầu |
| Cái chuông | Có ở gần mãi không? | Tổng mọi xác suất bị lệch | Tổng hữu hạn, có tiếng chuông cuối cùng | Hầu chắc chắn không phải là luôn luôn |
| Cơn mưa | Rộng bao nhiêu? | Số cần tìm viết thành kỳ vọng | Một con số có kèm dải | Mưa phải rơi đều |
| Bản đồ | Lũy thừa có vẽ được mọi đường bờ không? | Mỗi vị trí một đồng xu có xác suất ngửa bằng vị trí ấy, rồi lấy kỳ vọng của chiều cao tại tỉ lệ ngửa | $B_nf$ đến gần $f$ ở khắp nơi | Đường không được nhảy bậc |

::: {.verse}
**Điều cái cúc biết**

| Cái cúc qua rồi lại,
| Chẳng có chốn quay về.
| Càng thêm nhiều lượt đổ
| Càng dễ xa bến quê.
|
| Tỉ lệ cũng bị đẩy
| Mà lặng xuống dần dần:
| Càng về sau, cú đẩy
| Càng nhẹ đi nhiều phần.
|
| Hỏi thì hỏi tỉ lệ,
| Hẹn trước lúc dừng tay.
| Gạo dồn thành một đống
| Thì con số sai ngay.
:::

Người ta hỏi đồng xu xem ai rửa bát, và nó chỉ ông Arthur. Ông định hỏi lại một trăm lần và ghi xem nó trả lời như thế bao nhiêu lần. Sau lần thứ mười một ông muốn dừng. "Trước khi bắt đầu, ông đã định bao nhiêu lần tung?" Alice hỏi, rồi đưa cho ông chiếc đĩa.

## Cánh cửa tiếp theo

Ở mặt sau tờ giấy kẻ ô có một thứ mà chẳng ai đòi hỏi. Sau mỗi lượt, Alice lại vạch một nét phía trên con số chỉ số lần ngửa của lượt ấy. Hai mươi lượt, hai mươi nét. Chúng không nằm rải rác khắp nơi. Phần lớn chen nhau ở giữa, càng ra hai bên càng thưa.

![Hình 5. Hai mươi nét vạch của Alice. Bên phải là tấm bảng đinh ở chợ. Các ô hứng bên dưới được phủ một tấm khăn.](figs/05-vi.svg)

"Ngẫu nhiên thôi," Oliver nói. Nhưng cậu cũng đã vạch như thế cho cái nắp chai, còn ông Arthur thì trong lúc chờ nước sôi đã đem cân hết thìa gạo này đến thìa gạo khác. Ba tờ giấy chẳng liên quan gì đến nhau, vậy mà trông như người một nhà.

Ông Arthur biết còn một tờ giấy như thế nữa, mà to hơn nhiều. Ông quản chợ vừa mua một tấm bảng đóng đầy đinh. Người ta đổ cát vào từ phía trên, và gặp chiếc đinh nào thì hạt cát cũng phải rẽ trái hoặc rẽ phải. Dưới tấm bảng có những ô hứng cát, và trên các ô ấy vẫn còn phủ một tấm khăn. Ông quản chợ tin chắc rằng mình biết khi nhấc khăn lên sẽ thấy gì.

Trung bình thì lặng dần, điều ấy họ đã biết. Còn những sai số nhỏ sót lại thì trông ra sao?
