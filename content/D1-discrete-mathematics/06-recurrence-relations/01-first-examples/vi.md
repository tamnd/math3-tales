---
title: Viên cuối dài một hay dài hai
form: 2
quote: "Lối ra ga ấy à? Thưa bà, chính tay tôi lát, chỉ có điều lúc lát tôi đi giật lùi."
by: "Ông thợ lát đường, nói với một bà đang vội"
---

Ông thợ lát đường của Thành phố Những Cây Cầu có trí nhớ rất kém, mà ông chẳng lấy thế làm phiền. Lát xong lối đi nào, ông chỉ nhớ đúng một viên đá của lối ấy, là viên cuối cùng. Phần nằm trước viên cuối, theo ông, chẳng qua là một lối đi ngắn hơn. Lối ấy ông đã lát xong từ trước, hà cớ gì còn phải nhớ.

Sân của ông có tên là Chi nhánh lát đường. Trong sân có hai đống đá. Viên ngắn dài một mét, viên dài dài hai mét, viên nào cũng rộng một mét. Ông dùng chúng để lát lối đi trong vườn. Lối đi cũng rộng một mét, bắt đầu từ cổng vườn và chạy thẳng, đến khi đủ chiều dài khách đặt thì thôi.

Một sáng thứ hai, Tòa Thị chính gửi thư đến. Dạo này dân trong thành phố cứ đi nhầm vào vườn nhà khác, cho nên từ nay không được có hai lối đi giống hệt nhau. Thành phố cần những lối đi dài mười mét và muốn biết có tất cả bao nhiêu lối khác nhau. Lời đáp phải ghi vào một ô rất nhỏ. Alice, Oliver và giáo sư Abel chỉ định ghé vào hỏi đường, thế mà đến tối cả ba vẫn còn ở đó.

## Con số viết bằng mực

Trước hết phải thống nhất xem mình đếm cái gì. Muốn tả một lối đi, ta đọc tên các viên đá theo thứ tự, từ cổng cho đến hết. Hai lối đi khác nhau nếu khác viên hoặc khác thứ tự. Vậy ngắn rồi dài là một lối, dài rồi ngắn là lối khác, tuy cả hai đều gồm đúng hai viên ấy.

![Hình 1. Hai loại đá, và hai lối đi khác nhau cùng dài ba mét. Nét đậm là cổng vườn.](figs/01-vi.svg)

Oliver bắt đầu từ những khu vườn nhỏ. Dài một mét thì có một lối, chỉ gồm một viên ngắn. Hai mét thì có hai lối: hai viên ngắn, hoặc một viên dài. Ba mét thì có ba lối. Một, hai, ba! Thế là quá rõ. Cậu mượn bút của ông thợ và viết số 10 vào ô, bằng mực.

Trong lúc ấy, Alice ngồi vẽ các lối dài bốn mét. Cô bé vẽ được năm lối.

![Hình 2. Tất cả các lối đi dài một, hai, ba và bốn mét. Cổng ở bên trái.](figs/02-vi.svg)

Oliver soi từng lối một. Nhưng lối nào cũng đủ bốn mét, và chẳng có hai lối nào giống nhau. Ba số 1, 2, 3 nối nhau trông thật ngoan, vậy mà đến số thứ tư thì hỏng. Một dãy số trông thuận mắt chưa phải là một lý do.

Cứ vẽ tiếp đến mười mét thì cũng được. Nhưng khi ấy phải có người dám chắc là không sót lối nào, mà nhìn vào một đống giấy vẽ thì khó lòng biết được. Họ bèn đi hỏi ông thợ.

## Điều duy nhất ông nhớ

Lối đi năm mét gần đây nhất của ông trông thế nào? Ông thợ nghĩ rất lâu. Viên cuối cùng, ông nói, hoặc là viên ngắn, hoặc là viên dài. Hỏi thêm thì ông chịu.

Nghe vậy là đủ. Hãy chia mọi lối đi năm mét thành hai nhóm theo viên cuối, rồi nhấc viên ấy lên.

- Nếu viên cuối ngắn thì còn lại một lối đi bốn mét. Đó có thể là bất kỳ lối nào trong $5$ lối bốn mét, và cứ đặt thêm một viên ngắn vào cuối mỗi lối ấy thì được đúng một lối năm mét.
- Nếu viên cuối dài thì còn lại một lối đi ba mét, và có $3$ lối như thế.

Lối đi nào cũng kết thúc bằng một trong hai loại đá, nên không sót lối nào. Không lối nào kết thúc bằng cả hai, nên không lối nào bị đếm hai lần. Vậy có $5+3=8$ lối.

![Hình 3. Tám lối đi năm mét, chia nhóm theo viên cuối. Bỏ viên cuối đi thì còn các lối bốn mét và các lối ba mét.](figs/03-vi.svg)

Thay năm mét bằng chiều dài khác thì lý lẽ vẫn thế. Gọi $p_n$ là số lối đi dài $n$ mét. Với mọi chiều dài từ ba mét trở lên,

$$p_n=p_{n-1}+p_{n-2}.$$

Đọc thành lời: số lối của một chiều dài bằng tổng hai số đứng ngay trước. Một quy tắc như thế, tính mỗi số của dãy từ những số đứng trước, gọi là một **hệ thức truy hồi**.

Riêng quy tắc thì chưa biết con số nào cả. Phải có người cho biết bắt đầu từ đâu, và vì quy tắc nhìn lại hai số nên phải cho hai số: $p_1=1$ và $p_2=2$. Đó là các **giá trị ban đầu**. Đổi giá trị ban đầu thì vẫn quy tắc ấy cho ra dãy khác. Bắt đầu từ 1 và 3, dãy sẽ đi tiếp là 4, 7, 11.

| Chiều dài (mét) | Viên cuối ngắn | Viên cuối dài | Tất cả |
|---:|---:|---:|---:|
| 5 | 5 | 3 | 8 |
| 6 | 8 | 5 | 13 |
| 7 | 13 | 8 | 21 |
| 8 | 21 | 13 | 34 |
| 9 | 34 | 21 | 55 |
| 10 | 55 | 34 | 89 |

Có tám mươi chín lối đi dài mười mét. Oliver chữa số 10 thành số 89. Ông thợ hài lòng lắm. Ông bảo điều này ông vẫn biết từ lâu, chỉ trừ con số.

::: {.verse}
**Trí nhớ của ông thợ**

| Lối này ông lát hôm qua,
| Viên nào nằm trước, hỏi mà ông quên.
| Riêng viên nằm cuối nhớ liền:
| Dài hay ngắn vẫn còn nguyên trong đầu.
| Nhấc viên cuối, có gì đâu:
| Lối còn lại ngắn, từ lâu lát rồi.
| Bao nhiêu lối ngắn, ông ơi?
| Ông rằng đã chép ở nơi góc tường.
:::

## Chiếc đĩa to nhất

Ở góc sân có ba chiếc cọc, trên một cọc xếp năm phiến đá tròn có lỗ, phiến to nhất nằm dưới cùng. Đó là tòa tháp mà họ đã gặp ở Chương 7 của tập Nền móng: mỗi lần chỉ chuyển một đĩa, không bao giờ được đặt đĩa to lên đĩa nhỏ, và phải đưa cả tháp sang cọc khác. Lần ấy họ đã tìm được một cách. Đưa mọi đĩa, trừ đĩa to nhất, sang cọc phụ, chuyển đĩa to nhất, rồi đưa các đĩa kia về nằm lên trên. Vậy các đĩa nhỏ đi hai chuyến, còn đĩa to nhất đi một lần. Một đĩa thì cần 1 lần chuyển, hai đĩa cần $1+1+1=3$, ba đĩa cần $3+1+3=7$, rồi 15, và năm đĩa cần 31 lần. Nhưng Alice chưa yên tâm. Đến giờ họ chỉ mới biết rằng cách này làm được. Biết đâu có ai thật khéo lại cần ít lần chuyển hơn.

Lần này cũng chỉ nên nhìn vào một thứ thôi, là đĩa to nhất. Thế nào cũng có lúc đĩa này phải rời chỗ. Ngay trước lần rời chỗ đầu tiên, bên trên không được có đĩa nào. Cọc sắp sang cũng phải trống, vì đĩa nào nằm ở đó cũng nhỏ hơn. Vậy tất cả các đĩa nhỏ đang đứng trên cọc thứ ba, xếp thành một tháp. Muốn đưa chúng tới đó, số lần chuyển ít nhất cũng phải bằng số lần của cách nhanh nhất cho riêng các đĩa ấy.

![Hình 4. Ngay trước lúc đĩa to nhất trong bốn đĩa rời chỗ lần đầu. Ba đĩa kia chỉ có thể ở một nơi.](figs/04-vi.svg)

Đĩa to nhất có thể rời chỗ nhiều lần, nên hãy xem cả lần cuối cùng. Lần ấy đĩa sang cọc mà nó sẽ ở lại. Cọc này phải trống, và bên trên đĩa cũng lại không có gì. Vậy một lần nữa tất cả các đĩa nhỏ đang đứng trên cọc thứ ba. Chúng còn phải về nằm lên trên đĩa to nhất, nên lại tốn ít nhất chừng ấy lần chuyển nữa.

Gọi $T_n$ là số lần chuyển ít nhất có thể với $n$ đĩa. Các đĩa nhỏ cần $T_{n-1}$ lần trước khi đĩa to nhất rời chỗ lần đầu, và $T_{n-1}$ lần sau khi đĩa ấy chuyển lần cuối. Ở giữa, đĩa to nhất phải chuyển ít nhất một lần. Không ai làm nhanh hơn thế được, mà cách họ đã biết thì cần đúng chừng ấy:

$$T_n=2T_{n-1}+1,\qquad T_1=1.$$

Dãy này còn có cả công thức. Cộng 1 vào mỗi số, ta được 2, 4, 8, 16, 32. Cứ thế mãi, bởi

$$T_n+1=2T_{n-1}+2=2\,(T_{n-1}+1).$$

Cộng thêm một rồi thì mỗi lần số ấy gấp đúng hai. Số ấy là $2^n$, vậy $T_n=2^n-1$.

## Vạch phấn qua sân

Lúc họ sắp về, ông thợ còn hỏi thêm một câu. Ông định kẻ những vạch phấn thẳng, vạch nào cũng chạy suốt sân. Không có hai vạch nào song song, không có ba vạch nào gặp nhau tại một điểm, và mọi chỗ cắt nhau đều nằm trong sân. Hỏi các vạch chia sân thành bao nhiêu mảnh?

Chưa có vạch nào thì sân là một mảnh, rồi hai mảnh, rồi bốn. Lần này Oliver không nói là tám. Cậu kẻ vạch thứ ba, đếm, và được bảy.

![Hình 5. Vạch thứ ba cắt hai vạch kia tại hai điểm. Vì thế vạch này gồm ba đoạn, và mỗi đoạn chia một mảnh sân làm hai.](figs/05-vi.svg)

Hãy nhìn vạch kẻ sau cùng. Vạch thứ $n$ cắt $n-1$ vạch kia, mỗi vạch tại một điểm riêng. Các điểm ấy chia vạch mới thành $n$ đoạn. Mỗi đoạn chạy qua một mảnh sân và cắt mảnh ấy thành hai. Vậy vạch cuối làm sân thêm $n$ mảnh. Gọi $L_n$ là số mảnh khi có $n$ vạch thì

$$L_n=L_{n-1}+n,\qquad L_0=1,$$

và dãy số là 1, 2, 4, 7, 11. Cả hai điều kiện ở trên đều cần. Nếu vạch thứ ba đi qua đúng chỗ hai vạch đầu cắt nhau thì vạch ấy chỉ có hai đoạn, chỉ thêm hai mảnh, và sân chỉ có 6 mảnh. Nếu vạch thứ ba song song với một trong hai vạch kia thì nó chỉ cắt vạch còn lại. Khi ấy cũng chỉ có hai đoạn, và cũng chỉ có 6 mảnh.

![Hình 6. Hai lần vạch thứ ba chỉ có hai đoạn. Bên trái, vạch này đi qua chỗ cắt nhau. Bên phải, nó song song với vạch thứ nhất.](figs/06-vi.svg)

| Đếm cái gì | Phần cuối là | Quy tắc | Giá trị ban đầu | Dãy số |
|---|---|---|---|---|
| Lối đi dài $n$ mét | viên cuối | $p_n=p_{n-1}+p_{n-2}$ | $p_1=1,\ p_2=2$ | 1, 2, 3, 5, 8, 13 |
| Lần chuyển với $n$ đĩa | đĩa to nhất | $T_n=2T_{n-1}+1$ | $T_1=1$ | 1, 3, 7, 15, 31 |
| Mảnh sân với $n$ vạch | vạch cuối | $L_n=L_{n-1}+n$ | $L_0=1$ | 1, 2, 4, 7, 11 |

Những lá thư lạc phong bì ở Chương 5 cũng có hệ thức truy hồi: con số của mười lá bằng mười lần con số của chín lá, cộng thêm một. Cũng có thể tính con số ấy từ con số của chín lá và của tám lá, và truyện sau sẽ gặp lại quy tắc này.

## Con đường đã đi

![Hình 7. Từ một lá thư đến ba quy tắc.](figs/07-vi.svg)

::: {.verse}
**Bớt đi phần cuối**

| Tháp cao, lối thẳng, sân dài,
| Nhìn nguyên cả khối, chẳng ai đếm liền.
| Nhấc riêng phần cuối sang bên,
| Việc còn lại vẫn y nguyên, nhỏ thôi.
| Số đầu phải đếm, bạn ơi,
| Rồi theo quy tắc, thảnh thơi tính sau.
| Một, hai, ba đứng cạnh nhau,
| Chớ cầm bút mực viết mau số mười.
:::

Sáng hôm sau có lá thư thứ hai. Tòa Thị chính cảm ơn về con số 89, và giờ hỏi đến những lối đi dài một trăm mét. Oliver nhìn lại quy tắc. Cứ theo đó mà đi thì cũng đến nơi, nhưng phải leo qua từng số một ở giữa. Tòa tháp thì có công thức, muốn đến số nào là nhảy thẳng tới số ấy. Các lối đi có công thức nào không, hay lúc nào cũng phải leo từng bậc?

## Bí mật toán học

> **Hệ thức truy hồi** là quy tắc tính mỗi số $a_n$ của một dãy từ một hay nhiều số đứng trước. **Giá trị ban đầu** là những số đầu tiên, những số mà quy tắc không tính được. Quy tắc cùng với đủ các giá trị ban đầu quyết định cả dãy.
>
> **Để tìm một hệ thức truy hồi:** bỏ phần cuối đi, chia mọi trường hợp thành nhóm theo phần cuối ấy, rồi đếm phần còn lại. Nếu mỗi trường hợp nằm trong đúng một nhóm thì cộng các nhóm.
>
> $$\begin{gathered}p_n=p_{n-1}+p_{n-2}\\T_n=2T_{n-1}+1=2^n-1\\L_n=L_{n-1}+n\end{gathered}$$

Hãy đọc $p_{n-1}$ là "số lối đi khi ngắn đi một mét". Chữ nhỏ bên dưới cho biết đang nói đến số thứ mấy trong dãy. Đó không phải là phép nhân.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nói rõ mình đếm gì | Ngắn rồi dài khác với dài rồi ngắn | Trước khi đếm bất cứ thứ gì |
| Hệ thức truy hồi | Viên cuối, và một lối đi ngắn hơn | Tính một số từ những số nhỏ hơn |
| Giá trị ban đầu | Hai chiều dài đầu tiên, vẽ bằng tay | Thiếu chúng thì quy tắc không bắt đầu được |
| Dãy đẹp chưa phải lý do | Số 10 viết mực phải chữa thành 89 | Để dè chừng sau 1, 2, 3 |
| Không ai làm nhanh hơn | Đĩa to nhất cần một cọc trống | Chứng tỏ một cách là ngắn nhất |

## Thử nghĩ xem

1. Ông thợ có thêm đống đá thứ ba, mỗi viên dài ba mét. Quy tắc thay đổi thế nào, và giờ cần mấy giá trị ban đầu?
2. Có người khách không muốn hai viên dài nằm cạnh nhau. Khi ấy còn nói được "nếu viên cuối dài thì trước viên ấy là lối nào dài $n-2$ mét cũng được" không? Hãy tìm quy tắc đúng.
3. Khi chứng tỏ không có cách nào ngắn hơn $2T_{n-1}+1$, vì sao phải xét cả lần chuyển đầu lẫn lần chuyển cuối của đĩa to nhất, mà không chỉ một trong hai?

::: {.answers}
**Lời giải.** 1. Viên cuối dài một, hai hoặc ba mét, nên $p_n=p_{n-1}+p_{n-2}+p_{n-3}$. Quy tắc nhìn lại ba số nên cần ba giá trị ban đầu: 1, 2 và 4. Với bốn mét, ta được $4+2+1=7$ lối. 2. Không, vì lối ấy có thể kết thúc bằng một viên dài. Ngay trước viên dài phải là một viên ngắn, còn trước ba mét ấy thì lối đi hợp lệ nào cũng được. Vậy từ bốn mét trở lên, số lối của $n$ mét bằng số của $n-1$ cộng số của $n-3$, còn giá trị ban đầu là 1, 2 và 3 cho một, hai và ba mét. Với bốn mét, quy tắc cho $3+1=4$: trong năm lối chỉ có dài, dài là bị cấm. 3. Có thể ai đó chuyển đĩa to nhất nhiều lần. Trước lần đầu, các đĩa nhỏ phải được dựng thành tháp trên một cọc, và sau lần cuối, chúng phải được dựng lại bên trên đĩa ấy. Hai phần việc ấy không chồng lên nhau, nên được tính cả hai, dù ở giữa có xảy ra chuyện gì.
:::

## Ghi chú lịch sử

**Âm tiết cuối câu.** Ở Ấn Độ xưa, người ta từng hỏi có bao nhiêu cách xếp âm tiết ngắn và âm tiết dài thành một câu thơ, nếu một âm tiết dài mất thời gian bằng hai âm tiết ngắn. Học giả Hemchandra trả lời câu hỏi này trong một cuốn sách viết khoảng năm 1150. Câu thơ kết thúc bằng một âm tiết ngắn hoặc một âm tiết dài, nên số cách của mỗi độ dài bằng tổng của hai số đứng trước. Đó chính là lập luận về viên đá cuối cùng, sớm hơn chừng năm mươi năm so với cuốn sách có bầy thỏ nổi tiếng của Fibonacci. Trước đó, khoảng năm 1135, Gopala đã nghiên cứu những số này, còn các dãy theo cùng quy tắc thì ở Ấn Độ người ta đã biết từ thế kỷ 7.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hemchandra", MacTutor History of Mathematics.*

**Tòa tháp của ông Claus.** Trò chơi Tháp Hà Nội ra mắt năm 1883, đề tên tác giả là M. Claus. Muốn tìm người nghĩ ra trò này thì chẳng phải đi đâu xa. Đảo các chữ cái trong tên Claus, ta được Lucas, và Édouard Lucas là một nhà toán học người Pháp. Ông còn viết bộ sách bốn tập về các trò chơi toán học. Ai muốn tận mắt thấy một hệ thức truy hồi thì cứ chơi thử: trong cách chuyển năm đĩa có hai lần nguyên cách chuyển bốn đĩa, với một lần chuyển ở giữa.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Édouard Lucas", MacTutor History of Mathematics.*
