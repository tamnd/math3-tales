---
title: Sai khác một hệ số
form: 2
quote: "Nhanh gấp ba mọi thư ký! Việc thư ký của bạn làm mất ba trăm năm, máy này chỉ cần đúng một trăm năm."
by: "Tờ quảng cáo trong thùng đựng chiếc máy đọc số"
---

Cái thùng được mở từ bên trong, vì chiếc máy nhanh nhẹn đến mức chẳng buồn đợi ai. Máy có một con mắt thủy tinh, bốn bánh xe nhỏ và một cái còi. Bác hoa tiêu mỗi giây nhìn được bốn lần, còn máy nhìn được mười hai lần. Bác lót cho máy một cái đệm trên ghế của mình, rồi nhờ một việc mà bác muốn biết từ lâu: trong cảng này có hai chiếc thuyền nào mang cùng một số hiệu không? Số là dạo này có người cứ nhận nhầm lươn của người khác.

## Bốn mươi tiếng còi

Bến trước có 40 chiếc thuyền. Máy so mỗi chiếc với mỗi chiếc, hễ thấy hai số bằng nhau thì huýt còi. Còi vang bốn mươi tiếng. Bác hoa tiêu đã kịp cho gọi bốn mươi viên cảnh sát thì Alice mới xem đến bản ghi. Máy đã so thuyền 3 với thuyền 3, thuyền 8 với thuyền 8, cứ thế cho đến hết. Chiếc nào mà chẳng cùng số với chính mình.

Cô bé vẽ một hình vuông cho một bến nhỏ hơn, chỉ có 6 chiếc thuyền. Mỗi ô là một lần so: thuyền của hàng với thuyền của cột.

![Hình 1. Mọi lần so của 6 chiếc thuyền. Ô cam huýt còi vô ích, ô xám hỏi lại điều ô xanh đã hỏi.](figs/01-vi.svg)

Có $6\cdot6=36$ ô. Trên đường chéo có 6 ô so một chiếc thuyền với chính mình. 30 ô còn lại đi thành từng đôi, vì so 8 với 3 cũng là câu hỏi của 3 với 8. Vậy chỉ cần 15 lần so. Với 40 chiếc thuyền thì có 1600 ô, và chỉ cần $\frac{1600-40}2=780$ lần. Với $n$ chiếc thuyền, số lần so là

$$\frac{n(n-1)}2$$

Sửa xong, máy lặng lẽ làm trong 65 giây, và cả bến trước được minh oan.

## Tấm bảng đầy móc

Oliver hơi chạnh lòng vì chiếc máy. Cậu lấy một tấm bảng có sẵn móc cho từng số hiệu, xếp theo thứ tự, rồi treo cho mỗi chiếc thuyền một tấm thẻ. Đọc số, đi đến cái móc, treo thẻ rồi quay về hết 20 bước, mà mỗi giây Oliver làm được một bước. Nếu trên móc đã có sẵn một tấm thẻ thì có hai chiếc thuyền mang số ấy.

![Hình 2. Một góc tấm bảng của Oliver. Trên móc 14 có hai tấm thẻ.](figs/02-vi.svg)

Cậu chẳng so một cặp nào. Chiếc thuyền nào cũng tốn của cậu 20 bước, dù còn mười chiếc khác hay mười nghìn chiếc khác. Vậy $n$ chiếc thuyền tốn $20n$ bước. Dưới đây là số giây mà mỗi bên cần.

| Số thuyền | Bác hoa tiêu, so mọi cặp | Máy, so mọi cặp | Oliver, tấm bảng |
|---:|---:|---:|---:|
| 40 | 195 | 65 | 800 |
| 121 | 1815 | 605 | 2420 |
| 161 | 3220 | 1073 | 3220 |
| 481 | 28 860 | 9620 | 9620 |
| 1000 | 124 875 | 41 625 | 20 000 |

Ở bến trước, Oliver về sau cùng, thua rất xa. Đến 161 chiếc thuyền thì cậu đuổi kịp bác hoa tiêu, đến 481 chiếc thì đuổi kịp máy. Từ đó về sau cậu không bao giờ thua nữa. Với cả cảng, máy cần hơn mười một tiếng rưỡi, còn Oliver cần khoảng năm tiếng rưỡi.

![Hình 3. Số giây cho $n$ chiếc thuyền. Máy nhanh gấp ba bác hoa tiêu, nhưng chỉ gặp Oliver muộn hơn một chút.](figs/03-vi.svg)

Thế là câu hỏi ở truyện trước đã có lời đáp. Nhanh gấp ba thì chỗ gặp nhau dời từ 161 sang 481, và chỉ được có thế. Một cái máy nhanh gấp trăm lần sẽ dời chỗ ấy đi xa hơn, nhưng chỗ ấy vẫn còn. Số cặp lớn lên như $n\cdot n$, nên thuyền càng đông thì mỗi chiếc càng tốn. Còn trên tấm bảng, chiếc nào cũng tốn như nhau.

::: {.verse}
**Chiếc máy và tấm bảng**

| Máy nhanh như mũi tên bay,
| Bến thưa, một phút loay hoay là rồi.
| Oliver cứ thảnh thơi,
| Mỗi thuyền một thẻ, đi rồi lại treo.
| Bến đông, máy phải chạy theo,
| Thuyền càng thêm chiếc, càng đèo lượt so.
| Thẻ treo chẳng phải đắn đo,
| Nghìn thuyền, cậu đã nằm co chờ rồi.
:::

## Cái nắp cho bản kê

Vậy ta cần một cách nói bỏ qua được những hệ số như số 3, mà vẫn giữ được chỗ khác nhau giữa $n$ và $n\cdot n$. Cuốn hướng dẫn đi kèm chiếc máy cho ta một ví dụ. Trước khi được sửa, máy tốn 3 bước cho mỗi ô của hình vuông, 5 bước để lăn đến mỗi chiếc thuyền, và 7 bước để tự lên dây cót:

$$T(n)=3n^2+5n+7$$

Với 1000 chiếc thuyền, $3n^2$ là 3 000 000, còn tất cả những thứ khác cộng lại là $5000+7=5007$. Máy khác thì số 3 sẽ thành số khác. Cái còn lại là bình phương.

Bây giờ hãy đậy lên bản kê ấy một cái nắp thật đơn giản: một con số nhân với $n^2$. Khi $n\ge1$ thì $n\le n^2$ và $1\le n^2$, nên

$$3n^2+5n+7\le3n^2+5n^2+7n^2=15n^2$$

Nắp $15n^2$ đậy vừa với mọi $n\ge1$. Nắp thấp hơn cũng được, miễn là bắt đầu muộn hơn. Nắp $4n^2$ đủ cao từ lúc $5n+7\le n^2$. Với $n=6$ thì chưa được, vì $37>36$. Với $n=7$ thì được, vì $42\le49$, và từ đó trở đi, cứ thêm một chiếc thuyền thì $n^2$ tăng nhiều hơn $5n+7$.

![Hình 4. Bản kê và cái nắp $4n^2$. Đến 6 chiếc thuyền nắp còn thấp quá, từ 7 chiếc trở đi thì vừa.](figs/04-vi.svg)

Ta viết $T(n)=O(n^2)$, đọc là "$T$ là **O lớn** của $n^2$", hay nói gọn là $T$ không vượt quá cỡ $n^2$, nếu có một số cố định $C>0$ và một chỗ mà từ đó trở đi luôn có $T(n)\le C\cdot n^2$. Thay $n^2$ bằng một $g(n)$ khác thì cũng nói như vậy. Ai khẳng định điều này thì phải đưa ra một số $C$ và một chỗ bắt đầu, nhưng không ai đòi phải là số nhỏ nhất. Số $C$ nuốt mất tốc độ của máy, còn chỗ bắt đầu nuốt mất những bến nhỏ.

Thế $n^2$ có phải là $O(n)$ không? Nếu phải thì một cái nắp cố định $C\cdot n$ nào đó phải đủ cao. Thử $C=10$: đến $n=11$ đã có $121>110$. Thử $C=1000$ thì bình phương hất tung nắp ở $n=1001$. Bạn chọn số $C$ nào cũng thế, vì $n^2$ là $n$ lần $n$, lớn hơn $C$ lần $n$ ngay khi $n$ lớn hơn $C$. Vậy câu trả lời là không, và đó là lý do chẳng hệ số nào cứu được chiếc máy.

![Hình 5. Ba cái nắp có dạng $C\cdot n$, và bình phương hất tung cả ba.](figs/05-vi.svg)

## Đọc từ trái sang phải

Dấu $=$ trong $T(n)=O(n^2)$ là một thói quen cũ, không phải một đẳng thức. Hãy đọc nó là "là". Ta có $n=O(n^2)$ và $n^2=O(n^2)$, vậy mà $n$ đâu phải $n^2$. Mèo là động vật, hoa tiêu cũng là động vật, nhưng không vì thế mà hoa tiêu là mèo. Không ai viết câu ấy theo chiều từ phải sang trái.

Hơn nữa, cái nắp chỉ nói "không quá". Nói $20n$ bước của Oliver là $O(n^2)$ thì đúng, cũng như nói bác hoa tiêu chưa đến ba trăm tuổi thì đúng. Muốn nói nhiều hơn, ta cần thêm một cái sàn. Ta viết $T(n)=\Omega(n^2)$, đọc là "Omega lớn", nếu có một số cố định $c>0$ sao cho từ một chỗ nào đó trở đi $T(n)\ge c\cdot n^2$. Nếu có cả hai, ta viết $T(n)=\Theta(n^2)$, đọc là "Theta lớn": bản kê và $n^2$ lớn lên cùng một kiểu, chỉ **sai khác một hệ số**.

Với bản kê của máy, tìm sàn rất nhanh, vì $5n+7$ không âm nên $T(n)\ge3n^2$. Chia bản kê cho $n^2$ thì sẽ thấy cả sàn lẫn nắp.

![Hình 6. Số bước chia cho $n^2$. Từ 7 chiếc thuyền trở đi, mọi điểm đều nằm giữa sàn 3 và nắp 4.](figs/06-vi.svg)

## Quy tắc ghép nắp

Phần lớn các lần, người ta chẳng phải đi tìm số $C$, vì các nắp ghép được với nhau.

| Quy tắc | Ví dụ | Vì sao |
|---|---|---|
| Hệ số cố định bị nuốt mất | $100n=O(n)$ | Chui vào trong $C$ |
| Trong một tổng, phần lớn nhất thắng | $n^2+n=O(n^2)$ | $n\le n^2$ nên tổng không quá $2n^2$ |
| Nắp nhân được với nhau | $n$ thuyền, mỗi thuyền $O(n)$: $O(n^2)$ | $n\cdot C\,n=C\,n^2$ |
| Nắp chồng được lên nhau | $f=O(n)$ và $n=O(n^2)$, nên $f=O(n^2)$ | Nắp đậy trên nắp vẫn là nắp |

Vậy trong $2n^3+10n^2+4$ chỉ có lũy thừa cao nhất là đáng kể, và tổng là $\Theta(n^3)$. Nắp có được nhờ hai quy tắc đầu, còn riêng $2n^3$ đã là sàn. Có phần mang dấu trừ cũng không sao, miễn là số đứng trước lũy thừa cao nhất là số dương. Trong $2n^3-10n^2$, phần đầu bằng $2n\cdot n^2$, và một nửa phần ấy đủ bù cho $10n^2$ kể từ $n\ge10$. Nửa còn lại, $n^3$, chính là sàn.

Còn một loại tổng nữa gặp luôn luôn, vì công việc thường làm theo vòng. Giả sử vòng 1 tốn 1 bước, vòng 2 tốn 2 bước, vòng $n$ tốn $n$ bước. Tổng cộng lớn cỡ nào, nếu không kể hệ số? Nắp thì có ngay: $n$ vòng, không vòng nào tốn quá $n$, nên không quá $n^2$. Muốn có sàn, hãy bỏ đi những vòng ít tốn, trước $\frac n2$. Còn lại ít nhất $\frac n2$ vòng, mỗi vòng tốn ít nhất $\frac n2$. Vậy tổng ít nhất là $\frac n2\cdot\frac n2=\frac{n^2}4$.

![Hình 7. Mười vòng, từ 1 đến 10 bước. Riêng sáu vòng tốn nhiều đã chứa trọn hình vuông đậm gồm $5\cdot5$ bước.](figs/07-vi.svg)

Với mười vòng, tổng là 55, nằm giữa 25 và 100. Nếu vòng thứ $k$ tốn $k^2$ bước thì vẫn hai câu ấy dùng được, và tổng là $\Theta(n^3)$. Nếu vòng thứ $k$ tốn $k^d$ bước thì tổng là $\Theta(n^{d+1})$.

## Con đường đã đi

![Hình 8. Từ một chiếc máy nhanh đến sàn và nắp.](figs/08-vi.svg)

Trên móc 14 có hai tấm thẻ. Một trong hai chiếc thuyền được sơn số mới, và từ đó lươn về đúng địa chỉ. Chiếc máy được đặt bên cửa sổ văn phòng bến cảng để đếm hải âu, và không còn so con hải âu nào với chính con ấy nữa.

::: {.verse}
**Bình phương dưới nắp**

| Gấp ba hay gấp chục,
| Nắp nhích lên lại vừa.
| Hệ số chui vào nắp,
| Chẳng ai phải tính thừa.
|
| Đem nắp của bậc nhất
| Đậy bình phương thì bung.
| Cứ chờ $n$ quá $C$
| Là nghe nắp bật tung.
:::

Oliver muốn biết ngoài $n$ và $n^2$ thì còn những kiểu lớn lên nào nữa. Nếu cho tất cả cùng xuất phát trong một cuộc đua, liệu có kẻ nào dẫn đầu suốt cả buổi sáng mà cuối cùng vẫn về bét không?

## Bí mật toán học

> Cho $f(n)$ và $g(n)$ là những số không âm.
>
> **Nắp:** $f(n)=O(g(n))$ nghĩa là có một số cố định $C>0$ và một chỗ $n_0$ sao cho $f(n)\le C\,g(n)$ với mọi $n\ge n_0$.
>
> **Sàn:** $f(n)=\Omega(g(n))$ nghĩa là có một số cố định $c>0$ và một chỗ $n_0$ sao cho $f(n)\ge c\,g(n)$ với mọi $n\ge n_0$.
>
> **Cả hai:** $f(n)=\Theta(g(n))$ nghĩa là $f(n)=O(g(n))$ và $f(n)=\Omega(g(n))$.
>
> **Lũy thừa:** nếu trong một tổng các lũy thừa của $n$, lũy thừa cao nhất là $n^d$ và số đứng trước là số dương, thì tổng ấy là $\Theta(n^d)$. Ngoài ra $1^d+2^d+\dots+n^d=\Theta(n^{d+1})$ với mỗi số nguyên $d\ge0$.

Cách đọc các ký hiệu: $O(n^2)$ đọc là "O lớn của n bình phương", $\Omega$ là chữ Hy Lạp Omega, $\Theta$ là chữ Hy Lạp Theta. Ký hiệu $n_0$, đọc là "n không", là chỗ mà từ đó trở đi lời hứa có hiệu lực. Chữ $C$ là một con số chọn một lần rồi thôi, không được lớn lên theo $n$. Nếu $f$ hay $g$ có thể âm thì ta lấy độ lớn của chúng, bỏ dấu đi.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mọi cặp | Hình vuông bỏ đường chéo rồi chia đôi | $\frac{n(n-1)}2$ lần so, $\Theta(n^2)$ |
| O lớn | Cái nắp đậy vừa từ một chỗ nào đó | Hứa "không quá cỡ này" |
| Omega lớn | Cái sàn | Hứa "không dưới cỡ này" |
| Theta lớn | Ở giữa sàn và nắp | Gọi tên kiểu lớn lên |
| Nửa trên | Sáu vòng tốn nhiều trong mười vòng | Tìm sàn cho một tổng |

## Thử nghĩ xem

1. Tìm một cái nắp dạng $C\cdot n$ cho $20n+300$, và chỗ mà từ đó nắp đậy vừa.
2. Một người bạn nói: "Cách của tôi là $O(n^2)$, cách của bạn là $O(n^3)$, vậy cách của tôi nhanh hơn." Câu ấy còn thiếu gì?
3. Vòng thứ $k$ có người làm $k$ bước. Người ấy bảo: mỗi số ấy là một số cố định, nên là $O(1)$, và $n$ vòng thì là $O(n)$. Nhưng tổng lại là $\Theta(n^2)$. Sai ở đâu?

::: {.answers}
**Lời giải.** 1. Chẳng hạn $C=21$: $20n+300\le21n$ đúng từ $n=300$ trở đi. Hoặc $C=320$, đậy vừa ngay từ $n=1$. 2. Nắp chỉ nói "không quá". Cách thứ hai có thể nằm thấp hơn nắp của mình rất nhiều, nên cần có một cái sàn cho nó. Vả lại khi $n$ nhỏ thì hệ số mới quyết định. 3. Nắp của các vòng là 1, 2, 3 và cứ thế, không có một số $C$ nào dùng được cho tất cả. Chỉ được cộng nắp của $n$ vòng khi cùng một số $C$ dùng được cho mọi vòng.
:::

## Ghi chú lịch sử

**Chữ của ai?** Năm 1976, Donald Knuth hỏi người làm tin học nên dùng những ký hiệu nào, rồi ông lần lại trong các sách cũ. Edmund Landau từng viết rằng ông gặp chữ $O$ lần đầu trong một cuốn sách của Paul Bachmann, in năm 1894, còn chữ $o$ nhỏ là do ông tự đặt. Knuth không tìm thấy chữ $\Omega$ nào trong các công trình của Landau. George Pólya, học trò của Landau, kể với ông rằng mình biết rõ $\Omega$ nghĩa là gì, nhưng chưa bao giờ dùng trong công trình của mình. Knuth đề nghị dùng $\Omega$ và $\Theta$ theo nghĩa như trong truyện này.

*Nguồn: D. E. Knuth, "Big Omicron and Big Omega and Big Theta", SIGACT News, tháng 4 đến tháng 6 năm 1976.*
