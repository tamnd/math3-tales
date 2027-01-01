---
title: Kẹo chia quanh bàn
form: 2
quote: "Không có ai nhìn thì chia đều cũng phí."
by: "Giáo sư Abel, nói với con mèo"
---

Ở cuối khu trò chơi, chỗ cầu tàu chấm dứt và biển bắt đầu, có một gian phòng mọc lên một cây cột buồm. Cây cột chui qua lỗ hổng trên mái kính rồi nhô ra giữa đám hải âu. Chẳng thấy con tàu nào. Bác thủy thủ trông cột bảo rằng ngày trước có con tàu cũng chỉ để đỡ cái cột, mà việc ấy thì sàn nhà làm cũng được.

Cạnh cột là một chiếc bàn tròn với tám cái ghế. Quanh mép bàn, chỗ người ta hay chạm hoa lá, ai đó đã sơn một câu: *Số kẹo của mỗi đứa trẻ bằng trung bình cộng số kẹo của hai đứa ngồi cạnh.* Nghĩa là lấy số kẹo của bạn bên trái cộng với số kẹo của bạn bên phải, rồi chia đôi. Hai bên có $2$ và $4$ chiếc thì bạn phải có $3$ chiếc.

Sáu đứa trẻ từ bãi biển đã ngồi sẵn ở đó. Alice và Oliver ngồi vào hai ghế cuối. Bác thủy thủ đặt giữa bàn một bao kẹo, kèm một con dao to, vì với bác thì nửa chiếc kẹo cũng vẫn là kẹo. Bác hẹn: bao giờ câu viết trên bàn đúng cùng một lúc ở cả tám ghế thì bác dọn trà.

![Hình 1. Chiếc bàn với tám cái ghế. Câu viết trên mép bàn đòi hỏi ở ghế nào cũng như nhau.](figs/01-vi.svg)

Vậy mỗi đứa trẻ có thể có bao nhiêu chiếc kẹo? Có thể có đứa nhiều hơn đứa khác không? Nếu muốn thử trước khi đọc tiếp, bạn hãy xếp tám cái cốc thành vòng tròn rồi chia đậu khô vào. Chia xong nhớ soát lại đủ tám cốc, kể cả chiếc cốc đầu tiên.

## Oliver xây bậc thang

Oliver bắt đầu từ ghế của mình rồi đi vòng sang phải. Cậu phát một chiếc, rồi hai chiếc, rồi ba chiếc, cứ thế cho đến tám. Trông ổn lắm. Đứa có $4$ chiếc ngồi giữa $3$ và $5$, mà một nửa của $8$ là $4$. Đứa có $7$ chiếc ngồi giữa $6$ và $8$, cũng đúng. Rồi cậu về đến ghế mình. Cậu có $1$ chiếc, hai bên là $8$ và $2$, nên đáng lẽ cậu phải có $5$.

Uốn một cầu thang thành vòng tròn thì thế nào cũng có một chỗ rơi thẳng từ bậc cao nhất xuống bậc thấp nhất. Oliver bèn đắp một quả đồi, lên ở bên này và xuống ở bên kia. Sau đó cậu san phẳng đỉnh đồi.

| Số kẹo, đi một vòng quanh bàn | Sai ở đâu | Chỗ ấy phải là |
|---|---|---|
| 1; 2; 3; 4; 5; 6; 7; 8 | ở số 1 và số 8 | 5 và 4 |
| 1; 2; 3; 4; 5; 4; 3; 2 | ở số 1 và số 5 | 2 và 4 |
| 1; 2; 3; 4; 4; 4; 3; 2 | ở số 1 và hai số 4 phía ngoài | 2, và hai lần 3½ |

![Hình 2. Cầu thang, quả đồi và quả đồi đỉnh phẳng của Oliver. Những ghế bị sai có vòng đậm bao quanh.](figs/02-vi.svg)

Lần nào sửa xong, ghế có $1$ chiếc vẫn sai, lại thêm một chỗ khác hỏng. Oliver có thể cứ thế làm đến bữa tối. Mà ba lần hỏng cũng chưa chứng tỏ rằng lần thứ tư phải hỏng. Nhưng Alice thì nhìn vào những chỗ bị sai, và cô thấy chúng có một điểm chung. Lần nào cũng có một đống nhiều nhất bị sai, và có một đống ít nhất bị sai. Còn lưng chừng sườn đồi thì ai cũng yên ổn.

## Hỏi ai trước?

Vì thế Alice không bắt đầu từ ghế số một. Cô hỏi cả tám đứa: ai nhiều kẹo nhất?

Ở đây câu hỏi ấy luôn có lời đáp. Cứ đi một vòng quanh bàn, nhớ lấy đống nhiều nhất đã gặp, qua đủ tám ghế là biết. Có khi hai đứa bằng nhau và không ai hơn hai đứa ấy. Khi đó chọn đứa nào cũng được.

Giả sử đứa nhiều nhất có $12$ chiếc. Theo câu viết trên bàn, hai bạn ngồi cạnh có tổng cộng $24$ chiếc. Giờ hãy xem hai bạn ấy có thể có bao nhiêu.

| Bên trái | Bên phải | Tổng | Được không? |
|---:|---:|---:|---|
| 10 | 14 | 24 | Không, 14 lớn hơn số lớn nhất |
| 11 | 13 | 24 | Không, 13 lớn hơn số lớn nhất |
| 12 | 12 | 24 | Được |
| 13 | 11 | 24 | Không, 13 lớn hơn số lớn nhất |

Chỉ cần một bên kém $12$ một phần tư chiếc kẹo, bên kia đã phải hơn $12$ một phần tư chiếc, mà không ai có nhiều đến thế. Vậy hai bên đều có đúng $12$ chiếc.

![Hình 3. Đứa trẻ nhiều kẹo nhất và hai bạn ngồi cạnh. Hai bạn phải có tổng cộng 24, mà không đống nào vượt quá vạch 12.](figs/03-vi.svg)

Nhưng như thế thì mỗi bạn ngồi cạnh cũng là một đứa nhiều kẹo nhất. Lại hỏi bạn ấy đúng câu vừa rồi, và những người ngồi cạnh bạn ấy cũng có $12$ chiếc. Cứ từ ghế này sang ghế kia, số $12$ đi quanh bàn cho đến khi gặp lại chính mình ở phía đối diện. Cả tám đứa có cùng một số kẹo.

![Hình 4. Từ một đứa nhiều kẹo nhất, cùng một con số lan sang hai phía. Sau bốn bước thì đủ cả tám ghế.](figs/04-vi.svg)

Con số $12$ không có gì đặc biệt. Đống nhiều nhất là bao nhiêu thì hai bên cũng phải bấy nhiêu. Nửa còn lại của câu trả lời thì kiểm tra rất nhanh: nếu ai cũng có như nhau thì số kẹo của mỗi người đúng bằng trung bình cộng của hai bên. Mỗi đứa ba chiếc cũng được, cả bàn hết $24$ chiếc. Năm chiếc cũng được, nửa chiếc cũng xong. Oliver mải tìm một cách chia thật khéo, hóa ra chẳng có cách nào như thế.

::: {.verse}
**Hỏi đống nhiều nhất**

| Hỏi ngay đống kẹo lưng đồi:
| "Bên hơn bên kém, hỏi tôi thêm phiền."
| Tìm người nhiều nhất hỏi liền:
| "Nhiều hơn tôi nữa, hai bên chẳng còn.
| Bên này bớt chút cỏn con,
| Bên kia vượt hẳn, sao tròn luật chung?"
| Thế là bằng. Hỏi đến cùng,
| Vòng quanh tám ghế, ung dung bằng đều.
:::

Trong lúc chờ ấm nước, Oliver ghi mẹo này lên chiếc bao đã rỗng, gọn trong ba dòng. Một, chọn một thứ so sánh được, chẳng hạn số kẹo. Hai, nói rõ vì sao có cái lớn nhất hoặc cái nhỏ nhất. Ba, nhìn vào đúng cái ấy, xem luật buộc nó phải thế nào. Giáo sư viết thêm cái tên mà sách vở vẫn dùng: **nguyên lý cực hạn**. "Cực hạn" nghĩa là ở tận cùng, không còn gì vượt quá được nữa.

## Khi không ai nhiều nhất

Dòng thứ hai trên bao là dòng hay bị quên. Có phải lúc nào cũng có cái lớn nhất không? Với tám đống kẹo thì có. Nhưng ngoài kia, dọc theo bờ biển, có một chiếc ghế dài mà bác thủy thủ quả quyết là không có đầu nào cả. Cứ mỗi chỗ cho một đứa trẻ ngồi, đứa nào cũng hơn đứa bên trái mình đúng một chiếc kẹo. Ở một quãng nào đó, số kẹo là $1$, $2$, $3$, $4$. Đứa có $3$ chiếc hài lòng, vì hai bên là $2$ và $4$. Nhìn đến đâu cũng thấy ai nấy hài lòng. Bên trái số $1$ là một đứa có $0$ chiếc, rồi đến những đứa nợ kẹo, đứa nợ một chiếc, đứa nợ hai chiếc. Số nợ là số âm: đứa nợ hai chiếc mang số $-2$.

![Hình 5. Một quãng của chiếc ghế dài vô tận. Ai cũng bằng trung bình cộng của hai bên, vậy mà không có hai đứa nào bằng nhau.](figs/05-vi.svg)

Câu viết trên bàn đúng ở mọi chỗ, thế mà chẳng có hai đứa nào bằng nhau. Phép chứng minh lúc nãy biến đi đâu? Nó mở đầu bằng đứa nhiều kẹo nhất. Trên ghế dài thì cạnh đứa nào cũng có một đứa nhiều hơn, chẳng ai nhiều nhất cả, nên phép chứng minh vấp ngay ở bước đầu.

Alice bèn lập một bảng, ghi xem ở đâu thì được phép hỏi cái lớn nhất hay cái nhỏ nhất.

| Các số | Có số lớn nhất không? | Có số nhỏ nhất không? |
|---|---|---|
| Hữu hạn số, như tám đống kẹo | Có | Có |
| Mọi số nguyên từ 0 trở lên | Không | Có, là số 0 |
| 1; ½; ¼; ⅛ và cứ thế mãi | Có, là số 1 | Không, số nào cũng còn chia đôi được |
| Mọi số nguyên, kể cả số âm | Không | Không |

Hàng thứ hai là hàng hay dùng nhất. Lấy một tập hợp số nguyên từ $0$ trở lên, có vô hạn số cũng không sao, miễn là không rỗng. Tập hợp ấy có số nhỏ nhất. Thật vậy, cứ bốc ra một số, chẳng hạn $1000$. Những số nhỏ hơn chỉ có thể là từ $0$ đến $999$, và chừng ấy số thì đếm được hết. Vậy hãy đi từ $0$ lên, gặp số đầu tiên thuộc tập hợp thì dừng.

## Nền nhà không có tường

Điều này dùng được ngay. Hãy hình dung một nền nhà lát gạch vuông, trải ra mãi về bốn phía. Trên mỗi viên gạch có một số nguyên chiếc kẹo, $0$ chiếc cũng được, nhưng không ai được nợ. Số kẹo ở mỗi viên bằng trung bình cộng của bốn viên có chung cạnh với viên ấy. Các viên gạch có thể khác nhau không?

Ở đây không hỏi số lớn nhất được, vì có khi chẳng có số nào như thế. Nhưng số nhỏ nhất thì có, ta vừa thấy xong. Giả sử đó là $7$. Bốn viên chung quanh có tổng cộng $28$ chiếc, và không viên nào dưới $7$. Nếu một viên hơn $7$ thì phải có viên khác kém $7$. Vậy cả bốn viên đều là $7$, rồi những viên cạnh chúng cũng là $7$, và cứ từng bước từ viên này sang viên bên cạnh, ta tới được mọi viên gạch trên nền. Viên nào cũng mang cùng một số.

![Hình 6. Số nhỏ nhất trên nền nhà vô tận. Trước hết bốn viên chung quanh phải bằng số ấy, rồi đến những viên kế tiếp.](figs/06-vi.svg)

Nếu cho phép nợ thì các viên gạch có thể khác nhau. Đánh số các cột gạch như đánh số chỗ ngồi trên chiếc ghế dài, rồi ghi lên mỗi viên số của cột chứa viên ấy. Khi đó hai viên trái phải cộng lại gấp đôi số ở giữa, còn hai viên trên dưới bằng đúng số ấy. Luật vẫn đúng ở mọi viên, mà các viên không bằng nhau.

## Con đường đã đi

![Hình 7. Ba bước của nguyên lý cực hạn, và kết quả của từng bước ở bàn kẹo.](figs/07-vi.svg)

Có hai dấu hiệu để nhận ra loại câu đố này. Một là có luật so sánh mỗi vật với những vật ở cạnh. Hai là có lý do để tồn tại cái lớn nhất hoặc cái nhỏ nhất. Ở giữa hàng, luật kiểu ấy nói được rất ít, vì bên này thiếu thì bên kia bù. Ở đống nhiều nhất thì không bên nào hơn được, nên cũng không bên nào được phép thiếu.

Rồi trà cũng được dọn ra, và rót đều cho mọi người, theo một cách mà bác thủy thủ không giải thích. Alice ngả người ra sau, ngước nhìn lên mái kính. Từ cây cột buồm, dây chằng tỏa ra khắp phía. Cô đưa mắt lần theo một sợi dây đến cây cột kế bên, rồi từ đó lần theo sợi khác. Nếu cột nào cũng có ít nhất ba sợi dây, liệu có phải lúc nào cũng đi được một vòng về chỗ cũ mà không qua cột nào hai lần?

## Bí mật toán học

> **Nguyên lý cực hạn.** (1) Chọn một đại lượng so sánh được. (2) Nói rõ vì sao có giá trị lớn nhất hoặc nhỏ nhất. (3) Xét đúng chỗ đạt giá trị ấy, rồi dựa vào chỗ không còn gì vượt quá nó.
>
> **Vì sao tồn tại.** Một tập hợp hữu hạn và không rỗng các số luôn có số lớn nhất và số nhỏ nhất. Một tập hợp không rỗng các số nguyên từ $0$ trở lên luôn có số nhỏ nhất, kể cả khi tập hợp ấy vô hạn.
>
> **Ở bàn kẹo.** Gọi $M$ là số lớn nhất, $a$ và $b$ là hai số ở cạnh. Khi đó
>
> $$\frac{a+b}2=M,\qquad a\le M,\qquad b\le M,$$
>
> nên $a=b=M$. Đi từng bước một, ta được mọi số đều bằng $M$.

Cách đọc các ký hiệu: $a\le M$ nghĩa là $a$ nhiều nhất là $M$. Nếu $a$ nhỏ hơn $M$ thì $b=2M-a$ sẽ lớn hơn $M$, mà điều đó không được phép. Với số nhỏ nhất $m$, ta chỉ việc đổi chiều các dấu: các số ở cạnh ít nhất là $m$, và vì thế bằng đúng $m$.

## Sổ tay của Alice

| Tôi biết gì | Tôi hỏi gì | Cẩn thận |
|---|---|---|
| Có hữu hạn vật | Cái lớn nhất hay cái nhỏ nhất, tùy ý | Có thể có hai cái cùng đứng đầu, lấy cái nào cũng được |
| Các số nguyên từ 0 trở lên, kể cả khi vô hạn | Chỉ hỏi số nhỏ nhất | Chưa chắc có số lớn nhất |
| Hàng vô hạn có nợ, hoặc những phần nhỏ dần mãi | Trước hết: có cái nào ở tận cùng không | Nếu không có, phép chứng minh vấp ngay ở bước đầu |
| Một luật về những vật cạnh nhau | Ở chỗ tận cùng, luật ấy buộc điều gì | Đi tiếp sang bên cạnh, và kiểm tra rằng đi được tới mọi chỗ |

## Thử nghĩ xem

1. Tám đứa trẻ ngồi thành hàng ngang chứ không thành vòng. Câu viết trên bàn đúng với sáu đứa ở giữa, còn hai đứa ngoài cùng không phải theo luật nào. Có chắc cả tám đứa bằng nhau không? Đứa nhiều kẹo nhất có thể ngồi ở đâu?
2. Trong một cái túi có một số số nguyên, ít nhất là một số và chỉ có hữu hạn số, số nào cũng lớn hơn $0$. Có người bảo: số nào trong túi cũng là tổng của hai số trong túi, hai số ấy có thể bằng nhau. Có thể như thế không? Nếu trong túi được có cả số nhỏ hơn $0$ thì sao?
3. Mười ngọn hải đăng nối với nhau bằng những con đường, từ ngọn nào cũng đi bộ được tới mọi ngọn khác. Số đèn của mỗi ngọn bằng trung bình cộng số đèn của những ngọn có đường nối thẳng với ngọn ấy. Mọi ngọn có cùng số đèn không? Ta dùng đến chữ "mười" ở chỗ nào, và dùng đến chuyện đi bộ ở chỗ nào?

::: {.answers}
**Lời giải.** 1. Không. Bây giờ chia $1$, $2$, $3$ rồi cứ thế đến $8$ là đúng luật. Nhưng ở đầu hàng hoặc cuối hàng luôn có một đứa nhiều kẹo nhất. Vì nếu đứa nhiều nhất ngồi ở giữa thì hai bên cũng có chừng ấy, và cứ thế cho đến tận đầu hàng. 2. Không thể. Hãy nhìn vào số nhỏ nhất trong túi. Hai số cộng lại thành nó đều không nhỏ hơn nó, nên tổng ít nhất gấp đôi số nhỏ nhất, như thế là quá lớn. Nếu có số nhỏ hơn $0$ thì được: lấy $-2$; $-1$; $1$ và $2$. Khi đó $-2=(-1)+(-1)$, $-1=(-2)+1$, $1=2+(-1)$ và $2=1+1$. 3. Có. Vì chỉ có mười ngọn nên có một số lớn nhất. Các ngọn ở cạnh không thể nhiều hơn, nên phải bằng. Vì từ ngọn nào cũng đi bộ được tới mọi ngọn khác, điều này lan ra cả mười ngọn. Nếu các ngọn hải đăng tách thành hai nhóm không có đường nối, mỗi nhóm có thể có một con số riêng.
:::

## Ghi chú lịch sử

**Cầu thang phải hết.** Trong quyển VII của bộ *Cơ sở*, Euclid chứng minh rằng hợp số nào cũng chia hết cho một số nguyên tố nào đó. Ông lấy một ước số. Nếu ước ấy chưa phải là số nguyên tố, ông lấy tiếp một ước của nó, rồi cứ thế. Ông viết: nếu mãi không gặp số nguyên tố nào thì sẽ có một dãy số vô tận, số sau nhỏ hơn số trước, và điều đó "không thể xảy ra với các số". Trong bản in do ông biên tập, David Joyce nhận xét rằng ở đây Euclid dùng một nguyên lý mà không phát biểu ra: dãy số giảm dần thì hữu hạn. Cũng vì lẽ ấy mà Alice lúc nào cũng được phép hỏi số nguyên nhỏ nhất kể từ $0$ trở lên.

*Nguồn: Euclid, Cơ sở, quyển VII, mệnh đề 31, kèm lời dẫn của David E. Joyce, Đại học Clark, mở ngày 1 tháng 1 năm 2027.*
